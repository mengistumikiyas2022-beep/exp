"""2017 E.C. Chemistry · Question 4 — the catalyst of the Ostwald process (NH₃ → HNO₃) is platinum, Pt (answer D).

What the animation shows:
    * hook: an NH₃ tank pipes gas into a mystery box with a "?" and HNO₃ comes out the other side; an Fe tile and a
      Pt-gauze tile pop up under it ("iron or platinum?").
    * the trap: option B (Fe) gets a chip "Fe → NH₃ (Haber)", but the stem asks for HNO₃.
    * INDUSTRIAL CHEMISTRY MAP: three factories — Haber (N₂ + 3H₂ ⇌ 2NH₃, catalyst Fe), Ostwald (NH₃ → NO → NO₂ →
      HNO₃, catalyst "?"), Contact (SO₂ → SO₃ → H₂SO₄, catalyst V₂O₅); a pipe carries Haber's ammonia INTO the Ostwald
      factory (molecules flowing) — that is why students mix up Fe and Pt (a dashed "Fe?" arrow wobbles to Ostwald).
    * OSTWALD CONVERTER: NH₃ + air molecules flow through a three-layer Pt–Rh gauze; a live readout heats it
      25 → 900 °C, the gauze glows, and only when it is hot do the molecules leave as NO + H₂O (cold gauze: nothing).
    * ATOM BOOKKEEPING: 4 NH₃ + 5 O₂ (26 atoms) fly through the glowing gauze and re-form into 4 NO + 6 H₂O.
    * ACID: NO + air → brown NO₂ in a chamber, then an absorption tower with falling water drops; the liquid at
      the bottom fills with HNO₃ (live % readout).
    * MATCHING GAME: catalyst tiles snap into factory sockets: Fe → Haber, Pt → Ostwald, V₂O₅ → Contact; CuO is left
      over with no factory.
    * tip: "make NH₃ → Fe · burn NH₃ → Pt → HNO₃" ("Platinum for nitric"), recap.
Colour code: Haber / Fe / NH₃ → blue · Ostwald / Pt / HNO₃ → amber (hot gauze) · Contact / V₂O₅ / H₂SO₄ → violet ·
CuO → grey · atoms: N blue, O red, H white · NO₂ → brown.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_HAB = "#60A5FA"    # Haber / Fe / NH3
C_OST = "#F59E0B"    # Ostwald / Pt / HNO3
C_CON = "#C084FC"    # Contact / V2O5 / H2SO4
C_CU = "#94A3B8"     # CuO (no factory)
C_N, C_O, C_H = "#3B82F6", "#EF4444", "#F1F5F9"
C_NO2 = "#B45309"    # brown NO2 gas
C_WAT = "#38BDF8"    # water
COLD, HOT1, HOT2 = "#57534E", "#FB923C", "#FEF3C7"
STEEL = "#1E293B"

_vs.SUB_COLOURS += [(r"Haber( process)?|\bFe\b|NH₃", C_HAB), (r"Ostwald( process| converter)?|Pt–Rh gauze|Pt gauze|"
                                                             r"\bPt\b|HNO₃", C_OST),
                    (r"Contact( process)?|V₂O₅|H₂SO₄", C_CON), (r"CuO", C_CU), (r"NO₂", "#F59E0B")]


def sf(s):
    """chemical formulas upright and sans: $HNO_3$ → $\\mathsf{HNO_3}$ (display only; the exam wording is unchanged)."""
    import re
    return re.sub(r"\$(.+?)\$", lambda m: "$\\mathsf{" + m.group(1) + "}$", s)


def tx(s, color=INK, size=40):
    """bold sans LaTeX with $formulas$ (rendered upright)."""
    return tex_line(sf(s), size, color)


# ------------------------------------------------------------------------------------------------ little pictures
def atom(col, r, shine=True):
    c = Circle(radius=r, fill_color=col, fill_opacity=1, stroke_color=BG, stroke_width=1.5)
    if not shine:
        return c
    return VGroup(c, Dot(radius=r * 0.3, color=WHITE, fill_opacity=0.45).move_to(c.get_center() + r * 0.38 * UL))


GEOM = {   # atoms of each molecule: (element, offset in units of s)
    "NH3": [("H", (0, -0.24)), ("H", (0.21, 0.12)), ("H", (-0.21, 0.12)), ("N", (0, 0))],
    "O2": [("O", (-0.13, 0)), ("O", (0.13, 0))],
    "NO": [("N", (-0.15, 0)), ("O", (0.15, 0))],
    "H2O": [("H", (-0.19, -0.13)), ("H", (0.19, -0.13)), ("O", (0, 0))],
    "NO2": [("O", (-0.25, -0.1)), ("O", (0.25, -0.1)), ("N", (0, 0.04))],
}
RAD = {"N": 0.17, "O": 0.15, "H": 0.09}
COL = {"N": C_N, "O": C_O, "H": C_H}


def mol(kind, s=1.0, shine=False, pos=ORIGIN):
    g = VGroup(*[atom(COL[e], RAD[e] * s, shine).move_to(np.array([dx, dy, 0]) * s)
                 for e, (dx, dy) in GEOM[kind]])
    if kind == "NO2":
        g.add_to_back(Circle(radius=0.42 * s, fill_color=C_NO2, fill_opacity=0.45, stroke_width=0))
    return g.shift(pos)


def factory(col, w=2.3, sw=3):
    """a little chemical plant: sawtooth roof, chimney with a coloured band, lit windows."""
    h = 0.5 * w
    body = Rectangle(width=w, height=h, fill_color=STEEL, fill_opacity=1, stroke_color=col, stroke_width=sw)
    top, x0 = h / 2, -w / 2
    tw, th = 0.2 * w, 0.17 * w
    pts = [(x0, top)]
    for k in range(3):
        pts += [(x0 + k * tw, top + th), (x0 + (k + 1) * tw, top)]
    roof = Polygon(*[np.array([x, y, 0]) for x, y in pts], fill_color=STEEL, fill_opacity=1, stroke_color=col,
                   stroke_width=sw)
    chim = Rectangle(width=0.13 * w, height=0.55 * w, fill_color=STEEL, fill_opacity=1, stroke_color=col,
                     stroke_width=sw)
    chim.move_to([w / 2 - 0.17 * w, top + 0.275 * w, 0])
    band = Rectangle(width=0.13 * w, height=0.07 * w, fill_color=col, fill_opacity=1, stroke_width=0
                     ).move_to(chim.get_top() + DOWN * 0.08 * w)
    wins = VGroup(*[Square(0.13 * w, fill_color=col, fill_opacity=0.45, stroke_width=0) for _ in range(4)]
                  ).arrange(RIGHT, buff=0.08 * w).move_to(body.get_center() + DOWN * 0.03 * w)
    g = VGroup(chim, band, roof, body, wins)
    g.chim, g.body, g.wins = chim, body, wins
    return g


def puff(fac, col=INK, n=3):
    """smoke puffs rising from a factory's chimney (an animation)."""
    p0 = fac.chim.get_top()
    w = fac.chim.width
    anims = []
    for k in range(n):
        c = Circle(radius=w * 0.45, fill_color=col, fill_opacity=0.35, stroke_width=0).move_to(p0)
        anims.append(c.animate.shift(UP * w * (2.2 + k) + RIGHT * w * 0.8 * k).scale(2.2).set_opacity(0))
    return LaggedStart(*anims, lag_ratio=0.25)


def cat_chip(content, col, w=1.6, h=0.72, size=40):
    box = RoundedRectangle(corner_radius=0.14, width=w, height=h, fill_color=BG, fill_opacity=1, stroke_color=col,
                           stroke_width=3)
    t = content if isinstance(content, Mobject) else tx(content, col, size)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    return VGroup(box, t.move_to(box))


def gauze_icon(h=0.6, col=C_OST):
    """a small square of wire mesh (Pt–Rh gauze)."""
    sq = Square(h, stroke_color=col, stroke_width=2)
    lines = VGroup(*[Line([-h / 2 + h * k / 6, -h / 2, 0], [-h / 2 + h * k / 6, h / 2, 0]) for k in range(1, 6)],
                   *[Line([-h / 2, -h / 2 + h * k / 6, 0], [h / 2, -h / 2 + h * k / 6, 0]) for k in range(1, 6)])
    lines.set_stroke(col, 1.6)
    return VGroup(sq, lines)


def tank(col, h=1.4):
    body = RoundedRectangle(corner_radius=0.3 * h, width=0.75 * h, height=h, fill_color=STEEL, fill_opacity=1,
                            stroke_color=col, stroke_width=4)
    band = Rectangle(width=0.75 * h, height=0.18 * h, fill_color=col, fill_opacity=0.8, stroke_width=0).move_to(body)
    valve = Rectangle(width=0.2 * h, height=0.14 * h, fill_color=DIM, fill_opacity=1, stroke_width=0
                      ).next_to(body, UP, buff=0)
    return VGroup(body, band, valve)


def flask(col, h=1.4):
    P = [(-0.12, 0.5), (0.12, 0.5), (0.12, 0.2), (0.45, -0.5), (-0.45, -0.5), (-0.12, 0.2)]
    glass = Polygon(*[np.array([x, y, 0]) * h for x, y in P], fill_color=STEEL, fill_opacity=0.6, stroke_color=INK,
                    stroke_width=3)
    xe = 0.12 + (0.2 + 0.12) / 0.7 * 0.33
    liq = Polygon(*[np.array(p) * h for p in ([-0.43, -0.47, 0], [0.43, -0.47, 0], [xe, -0.12, 0], [-xe, -0.12, 0])],
                  fill_color=col, fill_opacity=0.85, stroke_width=0)
    return VGroup(liq, glass)


def flow_dots(path, tr, n=4, col=C_HAB, r=0.07, kind=None, s=0.55):
    """always_redraw: dots (or little molecules) spaced along `path`, moving with tracker `tr`."""
    def f():
        g = VGroup()
        for k in range(n):
            p = path.point_from_proportion((k / n + tr.get_value()) % 1.0)
            g.add(mol(kind, s).move_to(p) if kind else Dot(p, radius=r, color=col))
        return g.set_z_index(4)
    return always_redraw(f)


def pipe(points, col, width=16):
    path = VMobject().set_points_as_corners([np.array(p) for p in points])
    outer = path.copy().set_stroke("#334155", width)
    inner = path.copy().set_stroke(col, width * 0.45, opacity=0.35)
    g = VGroup(outer, inner)
    g.path = path
    return g


def ticker(speed):
    tr = ValueTracker(0.0)
    tr.add_updater(lambda m, dt: m.increment_value(speed * dt))
    return tr


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: NH3 in → ? → HNO3 out
    def beat_hook(self, c):
        if PORTRAIT:
            y, xs, hh, ty, tiles_y = 2.1, (-2.65, -0.3, 2.0), 1.3, 4.5, -0.5
        else:
            y, xs, hh, ty, tiles_y = 0.55, (-4.7, 0.0, 4.7), 1.5, 2.95, -1.75
        tk = tank(C_HAB, hh).move_to([xs[0], y, 0])
        box = RoundedRectangle(corner_radius=0.2, width=1.25 * hh, height=1.25 * hh, fill_color=STEEL, fill_opacity=1,
                               stroke_color=DIM, stroke_width=4).move_to([xs[1], y, 0])
        q = lat("?", 96 if not PORTRAIT else 80, color=C_ACC, weight=BOLD).move_to(box)
        fl = flask(C_OST, hh).move_to([xs[2], y, 0])
        l1 = tx("$NH_3$", C_HAB, 40).next_to(tk, DOWN, buff=0.25)
        l2 = tx("$HNO_3$", C_OST, 40).next_to(fl, DOWN, buff=0.25)
        p1 = pipe([tk.get_right(), box.get_left()], C_HAB, 12)
        p2 = pipe([box.get_right(), fl.get_left() + RIGHT * 0.15], C_OST, 12)
        tr = ticker(0.5)
        d1 = flow_dots(p1.path, tr, 4, kind="NH3", s=0.5 if PORTRAIT else 0.6)
        d2 = flow_dots(p2.path, tr, 3, col=C_OST, r=0.08)
        self.add(tr)
        self.sfx("whoosh", -12)
        self.play(FadeIn(tk, shift=RIGHT * 0.3), FadeIn(l1), Create(p1), FadeIn(box, scale=0.8), FadeIn(q, scale=0.4),
                  run_time=0.6)
        self.add(d1)
        c.until(self.at(c, "ናይትሪክ"))
        self.play(Create(p2), FadeIn(fl, shift=LEFT * 0.3), FadeIn(l2), run_time=0.5)
        self.add(d2)
        c.until(self.at(c, "በመሀል"))
        title = VGroup(am("በመሀል ያለው", 50, weight=BOLD), lat("catalyst?", 50, color=C_ACC, weight=BOLD)
                       ).arrange(DOWN if PORTRAIT else RIGHT, buff=0.25).move_to([L["cx"], ty, 0])
        fit(title)
        self.sfx("pop", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), Wiggle(q), run_time=0.6)
        fe = VGroup(cat_chip("Fe", C_HAB, 1.4, 0.8, 46), am("ብረት", 28, color=C_HAB)).arrange(DOWN, buff=0.15)
        pt = VGroup(cat_chip(VGroup(gauze_icon(0.5), tx("Pt", C_OST, 46)).arrange(RIGHT, buff=0.15), C_OST, 1.8, 0.8),
                    am("ፕላቲነም", 28, color=C_OST)).arrange(DOWN, buff=0.15)
        orr = am("ወይስ", 34, color=DIM)
        row = VGroup(fe, orr, pt).arrange(RIGHT, buff=0.5).move_to([L["cx"], tiles_y, 0])
        if PORTRAIT:
            row.scale(1.25)
        c.until(self.at(c, "ብረት"))
        self.sfx("pop", -10)
        self.play(FadeIn(fe, scale=0.5, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ፕላቲነም"))
        self.sfx("pop", -10)
        self.play(FadeIn(orr), FadeIn(pt, scale=0.5, shift=UP * 0.2), run_time=0.35)
        self.play(Indicate(fe, color=C_HAB), Indicate(pt, color=C_OST), Wiggle(q, scale_value=1.3),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ question card (formulas in LaTeX)
    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        badge = self.badge(self.BADGE)
        stem = texwrap(sf(q["stem"]), W, round((44 if PORTRAIT else 50) * k), hl=("Ostwald process", sf("$HNO_3$")),
                       hl_color=C_OST)
        self.q_hl = VGroup(*[m for ln in stem for m in ln.hl])
        rows = VGroup()
        fo = round((46 if PORTRAIT else 48) * k)
        for letter, t in q["options"].items():
            lt = lat(letter, L["opt"] + 6, color=C_ACCENT, weight=BOLD)
            body = VGroup(tx(t, INK, fo))
            h = max(body.height + 0.32, 0.78)
            box = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.32 if PORTRAIT else 0.42).set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        rows.arrange(DOWN, buff=0.12 if PORTRAIT else 0.14)
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3 if PORTRAIT else 0.36)
        stem.align_to(rows, LEFT)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        return card

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_trap(self, c):
        B = self.opts[1]
        self.play(B[0].animate.set_stroke(C_HAB, width=5), B[2].animate.set_color(C_HAB),
                  *[self.opts[j].animate.set_opacity(0.4) for j in (0, 2, 3)], run_time=c.t(0.08))
        chip = self.row_chip(1, [factory(C_HAB, 0.5, 1.5), am("Fe → NH₃ (Haber)", 24, color=INK)], color=C_HAB)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Wiggle(B[2]), run_time=0.6)
        c.until(self.at(c, "ግን"))
        hno = self.q_hl[-1]
        und = Underline(hno, color=C_OST, stroke_width=5, buff=0.05)
        self.sfx("pop", -10)
        self.play(Create(und), Indicate(hno, color=C_OST, scale_factor=1.3), run_time=0.6)
        neq = VGroup(MathTex(r"\neq", font_size=54, color=C_BAD), tx("$HNO_3$", C_OST, 38)).arrange(RIGHT, buff=0.15)
        neq.next_to(chip, LEFT, buff=0.3).set_z_index(12)
        self.play(FadeIn(neq, shift=RIGHT * 0.2), Indicate(chip, color=C_BAD), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the industrial chemistry map
    def build_map(self, names=("Haber", "Ostwald", "Contact")):
        spec = {"Haber": (C_HAB, r"$N_2 + 3H_2 \rightleftharpoons$", r"$2NH_3$"),
                "Ostwald": (C_OST, r"$NH_3 \to NO \to NO_2 \to$", r"$HNO_3$"),
                "Contact": (C_CON, r"$SO_2 \to SO_3 \to$", r"$H_2SO_4$")}
        F = {}
        for k, nm in enumerate(names):
            col, lhs, rhs = spec[nm]
            fac = factory(col, 1.9 if PORTRAIT else 2.3)
            eq = VGroup(tx(lhs, INK, 40), tx(rhs, col, 42)).arrange(RIGHT, buff=0.14)
            chip = VGroup(lat("catalyst", 22, color=DIM), cat_chip(lat("?", 40, color=DIM, weight=BOLD), DIM, 1.5, 0.7)
                          ).arrange(RIGHT, buff=0.2)
            if PORTRAIT:
                y = (3.7, 1.25, -1.2)[k]
                fac.move_to([-1.7, y, 0])
                title = VGroup(lat(nm, 36, color=col, weight=BOLD), lat("process", 24, color=DIM)).arrange(RIGHT, buff=0.15)
                fit(eq, 3.3)
                txt = VGroup(title, eq, chip).arrange(DOWN, buff=0.22)
                txt.move_to([1.15, y, 0])
            else:
                x = (-4.65, 0.0, 4.65)[k]
                fac.move_to([x, 1.2, 0])
                title = VGroup(lat(nm, 40, color=col, weight=BOLD), lat("process", 24, color=DIM)).arrange(DOWN, buff=0.06)
                title.move_to([x, 3.05, 0])
                fit(eq, 4.25)
                eq.move_to([x, -0.45, 0])
                chip.move_to([x, -1.5, 0])
            F[nm] = VGroup(fac, title, eq, chip)
            F[nm].fac, F[nm].title, F[nm].eq, F[nm].chip, F[nm].col = fac, title, eq, chip, col
        return F

    def show_factory(self, f, rt=0.5):
        self.sfx("pop", -12)
        self.play(FadeIn(f.fac, shift=UP * 0.3), FadeIn(f.title, shift=DOWN * 0.2), FadeIn(f.chip), run_time=rt)

    def set_catalyst(self, f, content, rt=0.6):
        old = f.chip[1]
        new = cat_chip(content, f.col, 1.5, 0.7, 40).move_to(old)
        self.sfx("ding", -12)
        self.play(Transform(old, new), Flash(old, color=f.col, line_length=0.25, flash_radius=0.7), puff(f.fac, f.col),
                  run_time=rt)

    def map_pipe(self, F):
        a, b = F["Haber"].fac.body, F["Ostwald"].fac.body
        if PORTRAIT:
            xl = -3.0
            pts = [a.get_left() + DOWN * 0.15, [xl, a.get_y() - 0.15, 0], [xl, b.get_y(), 0], b.get_left()]
        else:
            pts = [a.get_right() + DOWN * 0.15, b.get_left() + DOWN * 0.15]
        p = pipe(pts, C_HAB, 18)
        tr = ticker(0.35)
        dots = flow_dots(p.path, tr, 3 if PORTRAIT else 3, kind="NH3", s=0.55)
        lab = tx("$NH_3$", C_HAB, 30)
        if PORTRAIT:
            xl = -3.0
            lab.rotate(PI / 2)
            lab = VGroup(BackgroundRectangle(lab, color=BG, fill_opacity=1, buff=0.06), lab)
            lab.move_to([xl, (a.get_y() + b.get_y()) / 2, 0])
        else:
            lab.next_to(p.path, UP, buff=0.18)
        return p, tr, dots, lab.set_z_index(6)

    def beat_map(self, c):
        F = self.F = self.build_map()
        ground = Line([-7, F["Haber"].fac.get_bottom()[1], 0], [7, F["Haber"].fac.get_bottom()[1], 0],
                      stroke_color=DIM, stroke_width=2, stroke_opacity=0.5)
        self.play(Create(ground), run_time=c.t(0.1))
        for nm, mk in (("Haber", "ሀበር"), ("Ostwald", "ኦስትዋልድ"), ("Contact", "ኮንታክት")):
            c.until(self.at(c, mk))
            self.show_factory(F[nm], 0.45)
        self.play(*[puff(F[n].fac, F[n].col) for n in F], run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def dim(self, f, op=0.35):
        parts = [f.fac, f.title, f.chip]
        for m in parts:
            m.save_state()
        return [m.animate.set_opacity(op) for m in parts]

    def undim(self, f):
        return [Restore(m) for m in (f.fac, f.title, f.chip)]

    def beat_haber(self, c):
        f = self.F["Haber"]
        self.play(*self.dim(self.F["Ostwald"]), *self.dim(self.F["Contact"]), Indicate(f.title, color=f.col),
                  run_time=c.t(0.08))
        c.until(self.at(c, "ናይትሮጅንና"))
        self.play(Write(f.eq), run_time=max(0.6, min(1.6, self.at(c, "አሞኒያ") - c.elapsed + 0.6)))
        self.play(Indicate(f.eq[1], color=f.col, scale_factor=1.2), run_time=0.4)
        c.until(self.at(c, "አይረን"))
        self.set_catalyst(f, "Fe", 0.6)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_pipe(self, c):
        F = self.F
        o = F["Ostwald"]
        self.play(*self.undim(o), run_time=c.t(0.06))
        p, tr, dots, lab = self.map_pipe(F)
        c.until(self.at(c, "በቧንቧ"))
        self.add(tr)
        self.sfx("whoosh", -12)
        self.play(Create(p), FadeIn(lab), run_time=0.6)
        self.add(dots)
        c.until(self.at(c, "ኦስትዋልድ"))
        self.play(Write(o.eq), Indicate(o.title, color=o.col), run_time=1.1)
        c.until(self.at(c, "ለዚህ"))
        # the confusion: Fe from Haber "follows" the ammonia into Ostwald's catalyst slot
        src, dst = F["Haber"].chip[1], o.chip[1]
        ghost = src.copy().set_z_index(8)
        arr = DashedVMobject(CurvedArrow(src.get_top() + UP * 0.05, dst.get_top() + UP * 0.05, angle=-0.9,
                                         color=C_BAD, stroke_width=4), num_dashes=18)
        self.sfx("boing", -10)
        self.play(Create(arr), ghost.animate.move_to(dst.get_center() + UP * 0.05).scale(0.9), run_time=0.8)
        qm = lat("?", 54, color=C_BAD, weight=BOLD).next_to(o.chip, RIGHT, buff=0.15)
        self.play(Wiggle(ghost), FadeIn(qm, scale=0.4), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.confuse = VGroup(arr, ghost, qm)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_contact(self, c):
        F = self.F
        f = F["Contact"]
        self.drop(self.confuse, rt=0.25)
        self.play(*self.undim(f), run_time=c.t(0.08))
        self.play(Indicate(f.title, color=f.col), run_time=0.4)
        c.until(self.at(c, "ሰልፈሪክ"))
        self.play(Write(f.eq), run_time=1.0)
        c.until(self.at(c, "ቫናዲየም"))
        self.set_catalyst(f, "$V_2O_5$", 0.6)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the Ostwald converter (hot Pt–Rh gauze)
    def beat_converter(self, c, tt=False):
        if PORTRAIT:
            x0, x1, yc, hh, gx, sc = -3.35, 2.75, 1.75, 2.9, -0.3, 0.9
            y_title, y_lab, y_leg = 4.85, 3.75, -0.7
        else:
            x0, x1, yc, hh, gx, sc = -6.3, 6.3, 0.05, 2.6, 0.5, 1.0
            y_title, y_lab, y_leg = 3.5, 1.75, -1.75
        T = ValueTracker(25.0)

        def heat():
            return float(np.clip((T.get_value() - 150) / 750, 0, 1))
        tube = RoundedRectangle(corner_radius=0.4, width=x1 - x0, height=hh, fill_color="#0B1220", fill_opacity=1,
                                stroke_color=DIM, stroke_width=4).move_to([(x0 + x1) / 2, yc, 0])
        layers = VGroup()
        ys = np.arange(yc - hh / 2 + 0.1, yc + hh / 2 - 0.08, 0.1)
        for k in range(3):
            x = gx + (k - 1) * 0.16
            layers.add(VMobject().set_points_as_corners([[x + (0.045 if i % 2 else -0.045), y, 0]
                                                         for i, y in enumerate(ys)]))
        hatch = VGroup(*[Line([gx - 0.26, y, 0], [gx + 0.26, y, 0]) for y in ys[::2]])
        gz = VGroup(layers, hatch)

        def gz_col(m):
            h = heat()
            col = interpolate_color(ManimColor(COLD), ManimColor(HOT1), min(1, h / 0.75)) if h < 0.75 else \
                interpolate_color(ManimColor(HOT1), ManimColor(HOT2), (h - 0.75) / 0.25)
            m[0].set_stroke(col, 3)
            m[1].set_stroke(col, 1.5, opacity=0.8)
        gz_col(gz)
        gz.add_updater(gz_col)
        glow = VGroup(*[RoundedRectangle(corner_radius=0.25, width=0.6 + 0.4 * i, height=hh - 0.12, stroke_width=0,
                                         fill_color=HOT1, fill_opacity=0).move_to([gx, yc, 0]) for i in range(4)])
        glow.add_updater(lambda m: [r.set_fill(HOT1, opacity=0.2 * heat() * (1 - i / 4.5)) for i, r in enumerate(m)])
        glow.set_z_index(1)
        gz.set_z_index(3)
        rng = np.random.default_rng(7)
        N = 12 if PORTRAIT else 16
        u = (np.arange(N) + rng.uniform(-0.3, 0.3, N)) / N
        dy = rng.uniform(-0.33, 0.33, N) * hh
        s = ticker(0.075 if not tt else 0.09)

        def mols():
            g = VGroup()
            hot = T.get_value() > 650
            for i in range(N):
                f = (u[i] + s.get_value()) % 1.0
                x = x0 + 0.35 + f * (x1 - x0 - 0.7)
                y = yc + dy[i] + 0.06 * np.sin(4 * TAU * f + i)
                if abs(x - gx) < 0.22:
                    continue
                past = x > gx and hot
                kind = ("NO" if i % 2 == 0 else "H2O") if past else ("NH3" if i % 2 == 0 else "O2")
                g.add(mol(kind, sc).move_to([x, y, 0]))
            return g.set_z_index(2)
        flow = always_redraw(mols)
        title = VGroup(lat("Ostwald", 42, color=C_OST, weight=BOLD), lat("converter", 34, color=DIM)
                       ).arrange(RIGHT, buff=0.2).move_to([L["cx"], y_title, 0])
        lab_in = VGroup(tx("$NH_3$", C_HAB, 36), lat("+ air", 30, color=INK)).arrange(RIGHT, buff=0.15)
        lab_out = VGroup(tx("$NO$", C_OST, 36), tx("$+\\,H_2O$", INK, 34)).arrange(RIGHT, buff=0.12)
        gl = VGroup(tx("Pt–Rh", C_OST, 34), lat("gauze", 28, color=C_OST)).arrange(RIGHT, buff=0.12)
        rd = self.readout("T", T, "°C", decimals=0, color=C_OST, size=40 if not PORTRAIT else 36)
        if PORTRAIT:
            lab_in.move_to([x0 + 0.2 + lab_in.width / 2, yc - hh / 2 - 0.35, 0])
            lab_out.move_to([x1 - 0.1 - lab_out.width / 2, yc - hh / 2 - 0.35, 0])
            gl.move_to([gx, y_lab, 0])
            rd.move_to([L["cx"], y_title - 0.6, 0])
        else:
            lab_in.move_to([x0 + 0.5 + lab_in.width / 2, y_lab, 0])
            lab_out.move_to([x1 - 0.5 - lab_out.width / 2, y_lab, 0])
            gl.move_to([gx, 2.4, 0])
            rd.move_to([gx + 3.6, 2.4, 0])
        garr = Arrow(gl.get_bottom(), [gx, yc + hh / 2, 0], buff=0.08, color=C_OST, stroke_width=4)
        legend = VGroup(*[VGroup(atom(COL[e], RAD[e] * 1.2), lat(e, 26, color=DIM)).arrange(RIGHT, buff=0.1)
                          for e in ("N", "O", "H")]).arrange(RIGHT, buff=0.5).move_to([L["cx"], y_leg, 0])
        self.add(s)
        self.sfx("whoosh", -12)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(tube), FadeIn(gz), FadeIn(glow), FadeIn(legend),
                  run_time=c.t(0.08 if not tt else 0.06))
        self.add(flow)
        c.until(self.at(c, "አሞኒያ"))
        self.play(FadeIn(lab_in, shift=RIGHT * 0.2), FadeIn(gl), GrowArrow(garr), FadeIn(rd), run_time=0.5)
        c.until(self.at(c, "በጋለ"))
        self.sfx("whoosh", -10)
        heat_t = 1.6 if tt else 2.2
        self.play(T.animate.set_value(900), run_time=heat_t, rate_func=smooth)
        self.sfx("sparkle", -8)
        self.play(FadeIn(lab_out, shift=RIGHT * 0.2), Flash(gz.get_center(), color=HOT2, line_length=0.4,
                                                            flash_radius=hh / 2 + 0.1), run_time=0.6)
        self.conv = VGroup(title, tube, gz, glow, legend, lab_in, gl, garr, rd, lab_out)
        if not tt:
            self.play(Circumscribe(rd, color=C_OST), run_time=max(0.3, min(1.0, c.left(0.6))))
            self.wait(max(1 / 30, c.left(0.5)))
            return
        # TikTok: the rest of the chain and the acid flask
        c.until(self.at(c, "ናይትሪክ"))
        chain = VGroup(tx("$NO$", C_OST, 46), MathTex(r"\to", font_size=48, color=DIM),
                       VGroup(tx("$NO_2$", "#FDBA74", 46)), MathTex(r"\to", font_size=48, color=DIM),
                       tx("$HNO_3$", C_OST, 54)).arrange(RIGHT, buff=0.2)
        fk = flask(C_OST, 1.2)
        VGroup(chain, fk).arrange(RIGHT, buff=0.3).move_to([L["cx"], -1.65, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in chain], lag_ratio=0.25),
                  run_time=max(0.5, min(1.2, c.left(0.5))))
        self.sfx("ding", -10)
        self.play(FadeIn(fk, scale=0.5), Indicate(chain[-1], color=C_OST, scale_factor=1.25),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ atom bookkeeping: 4NH3 + 5O2 → 4NO + 6H2O
    def beat_atoms(self, c):
        s = 1.25
        eq = tx(r"$4NH_3 + 5O_2 \xrightarrow[\approx 900\,^\circ C]{Pt\text{--}Rh} 4NO + 6H_2O$", INK, 44)
        eq.move_to([0, 3.1, 0])
        T = ValueTracker(25.0)
        rd = self.readout("T", T, "°C", decimals=0, color=C_OST, size=36).move_to([0, 2.15, 0])
        gy0, gy1 = -2.25, 1.55
        gz = VGroup(*[VMobject().set_points_as_corners([[x + (0.05 if i % 2 else -0.05), y, 0] for i, y in
                                                         enumerate(np.arange(gy0, gy1, 0.1))]) for x in (-0.16, 0, 0.16)])
        gz.set_stroke(HOT1, 3)
        glow = VGroup(*[RoundedRectangle(corner_radius=0.25, width=0.6 + 0.4 * i, height=gy1 - gy0, stroke_width=0,
                                         fill_color=HOT1, fill_opacity=0.18 * (1 - i / 4.5)).move_to([0, (gy0 + gy1) / 2, 0])
                        for i in range(4)])
        # molecule slots
        reac = [("NH3", np.array([-5.0, y, 0])) for y in (1.0, 0.15, -0.7, -1.55)] + \
               [("O2", np.array([-2.6, y, 0])) for y in (1.1, 0.35, -0.4, -1.15, -1.9)]
        prod = [("NO", np.array([2.3, y, 0])) for y in (1.0, 0.15, -0.7, -1.55)] + \
               [("H2O", np.array([4.75, y, 0])) for y in (1.15, 0.53, -0.09, -0.71, -1.33, -1.95)]

        def atoms_of(kind, p):
            return [(e, p + np.array([dx, dy, 0]) * s) for e, (dx, dy) in GEOM[kind]]
        src = {"N": [], "H": [], "O": []}
        for kind, p in reac:
            for e, q in atoms_of(kind, p):
                src[e].append(q)
        dst = {"N": [], "H": [], "O": []}
        for kind, p in prod:
            for e, q in atoms_of(kind, p):
                dst[e].append(q)
        # NO_k takes N_k and the O atom k; H2O_m takes O atom 4+m and H atoms 2m, 2m+1 (counts: N 4, H 12, O 10)
        dots = VGroup()
        moves = []
        for e in ("O", "N", "H"):
            for a, b in zip(src[e], dst[e]):
                d = atom(COL[e], RAD[e] * s).move_to(a).set_z_index(3 if e == "H" else 4)
                dots.add(d)
                moves.append(d.animate(path_arc=-0.35).move_to(b))
        labL = VGroup(tx("$4NH_3$", C_HAB, 36).move_to([-5.0, 1.75, 0]), tx("$5O_2$", INK, 36).move_to([-2.6, 1.75, 0]))
        labR = VGroup(tx("$4NO$", C_OST, 36).move_to([2.3, 1.75, 0]), tx("$6H_2O$", INK, 36).move_to([4.75, 1.75, 0]))
        self.play(FadeIn(eq, shift=DOWN * 0.2), FadeIn(gz), FadeIn(glow),
                  LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.02), FadeIn(labL), run_time=c.t(0.12))
        c.until(self.at(c, "ሙቀቱ"))
        self.add(rd)
        self.play(T.animate.set_value(900), glow.animate.scale(1.1), run_time=1.6)
        self.play(Circumscribe(rd, color=C_OST), run_time=0.5)
        c.until(self.at(c, "በፕላቲነሙ"))
        self.sfx("whoosh", -10)
        t_end = self.at(c, "ውሃ")
        self.play(LaggedStart(*moves, lag_ratio=0.03), labL.animate.set_opacity(0.35), Flash([0, (gy0 + gy1) / 2, 0], color=HOT2, flash_radius=1.6,
                                                               line_length=0.4),
                  run_time=max(1.4, min(2.6, t_end - c.elapsed + 0.3)))
        self.sfx("ding", -10)
        self.play(FadeIn(labR, shift=UP * 0.2), Indicate(eq, color=C_OST, scale_factor=1.05),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ NO → brown NO2 → absorption tower → HNO3
    def beat_acid(self, c):
        ch = RoundedRectangle(corner_radius=0.3, width=3.4, height=3.0, fill_color="#0B1220", fill_opacity=1,
                              stroke_color=DIM, stroke_width=4).move_to([-4.0, -0.35, 0])
        cl = VGroup(tx("$NO$", C_OST, 32), lat("+ air", 26, color=DIM)).arrange(RIGHT, buff=0.12).next_to(ch, UP, buff=0.15)
        pos = [ch.get_center() + np.array(v) for v in ([-0.9, 0.8, 0], [0.7, 0.9, 0], [-0.1, 0.05, 0], [-1.0, -0.8, 0],
                                                        [0.85, -0.75, 0])]
        nos = VGroup(*[mol("NO", 1.3, True).move_to(p) for p in pos])
        eq1 = tx(r"$2NO + O_2 \to 2NO_2$", INK, 40).move_to([-4.0, 2.95, 0])
        tw = RoundedRectangle(corner_radius=0.25, width=1.9, height=4.4, fill_color="#0B1220", fill_opacity=1,
                              stroke_color=DIM, stroke_width=4).move_to([1.3, -0.2, 0])
        eq2 = VGroup(tx(r"$3NO_2 + H_2O$", INK, 38), tx(r"$\to 2HNO_3 + NO$", INK, 38)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([4.6, 1.6, 0])
        self.play(FadeIn(ch), FadeIn(cl), LaggedStart(*[FadeIn(m, scale=0.5) for m in nos], lag_ratio=0.1),
                  run_time=c.t(0.1))
        jig = ticker(1.0)
        self.add(jig)
        for k, m in enumerate(nos):
            base = m.get_center().copy()
            m.add_updater(lambda mm, b=base, k=k: mm.move_to(b + 0.08 * np.array(
                [np.sin(3 * jig.get_value() + k), np.cos(2.3 * jig.get_value() + 2 * k), 0])))
        c.until(self.at(c, "ከአየር"))
        o2s = VGroup(*[mol("O2", 1.3, True).move_to(ch.get_left() + LEFT * 1.0 + UP * (0.8 - 0.8 * k)) for k in range(3)])
        air = lat("air", 28, color=INK).next_to(o2s, UP, buff=0.2)
        self.play(FadeIn(o2s, shift=RIGHT * 0.4), FadeIn(air), run_time=0.5)
        self.play(*[m.animate.move_to(ch.get_center() + np.array([-0.4 + 0.4 * k, 0.4 - 0.4 * k, 0])).set_opacity(0)
                    for k, m in enumerate(o2s)], FadeOut(air), run_time=0.7)
        self.remove(o2s)
        c.until(self.at(c, "ቡናማ"))
        haze = RoundedRectangle(corner_radius=0.3, width=3.3, height=2.9, fill_color=C_NO2, fill_opacity=0.32,
                                stroke_width=0).move_to(ch)
        news = VGroup(*[mol("NO2", 1.3, True).move_to(m.get_center()) for m in nos])
        for m in nos:
            m.clear_updaters()
        self.sfx("pop", -10)
        self.play(FadeIn(haze), *[Transform(a, b) for a, b in zip(nos, news)], Write(eq1), run_time=1.0)
        brown = VGroup(tx("$NO_2$", "#FDBA74", 34), am("ቡናማ ጋዝ", 26, color="#FDBA74")).arrange(RIGHT, buff=0.15)
        brown.next_to(ch, DOWN, buff=0.2)
        self.play(FadeIn(brown, shift=UP * 0.1), run_time=0.4)
        c.until(self.at(c, "በውሃ"))
        pp = pipe([ch.get_right() + DOWN * 1.0, [tw.get_left()[0] + 0.05, ch.get_y() - 1.0, 0]], C_NO2, 16)
        lvl = ValueTracker(0.0)
        pct = ValueTracker(0.0)
        bottom = tw.get_bottom()[1] + 0.12

        def liquid():
            h = max(0.02, lvl.get_value())
            r = Rectangle(width=1.7, height=h, fill_color=C_OST, fill_opacity=0.75, stroke_width=0)
            return r.move_to([tw.get_x(), bottom + h / 2, 0]).set_z_index(1)
        liq = always_redraw(liquid)
        w = ticker(0.8)

        def drops():
            g = VGroup()
            top = tw.get_top()[1] - 0.25
            for k in range(9):
                f = (k / 9 + w.get_value()) % 1.0
                y = top - f * (top - bottom - lvl.get_value())
                g.add(Dot([tw.get_x() + 0.55 * np.sin(2.1 * k), y, 0], radius=0.06, color=C_WAT))
            for k in range(6):
                f = (k / 6 + 0.7 * w.get_value()) % 1.0
                y = bottom + lvl.get_value() + 0.1 + f * 2.4
                g.add(Circle(radius=0.12, fill_color=C_NO2, fill_opacity=0.7 * (1 - f), stroke_width=0)
                      .move_to([tw.get_x() + 0.4 * np.cos(1.7 * k), y, 0]))
            return g.set_z_index(2)
        dr = always_redraw(drops)
        wl = VGroup(tx("$H_2O$", C_WAT, 30), Arrow(UP * 0.3, DOWN * 0.3, color=C_WAT, stroke_width=4, buff=0)
                    ).arrange(DOWN, buff=0.08).next_to(tw, UP, buff=0.1)
        self.play(Create(pp), FadeIn(tw), FadeIn(wl), run_time=0.5)
        self.add(w, liq, dr)
        rd = self.readout(r"\mathrm{HNO_3}", pct, "%", decimals=0, color=C_OST, size=36).move_to([4.6, -1.3, 0])
        self.play(Write(eq2), FadeIn(rd), run_time=0.9)
        t_end = c.dur - 0.7
        self.play(lvl.animate.set_value(1.5), pct.animate.set_value(60), run_time=max(0.8, t_end - c.elapsed),
                  rate_func=linear)
        lab = tx("$HNO_3$", BG, 34).move_to([tw.get_x(), bottom + 0.45, 0]).set_z_index(5)
        self.sfx("ding", -10)
        self.play(FadeIn(lab, scale=0.6), Indicate(eq2[1], color=C_OST, scale_factor=1.08),
                  run_time=max(1 / 30, min(0.6, c.left(0.8))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ matching game: catalyst → factory
    def beat_match(self, c):
        title = am("Catalyst ማዛመጃ", 44, weight=BOLD).move_to([0, 3.25, 0])
        spec = [("Haber", "$NH_3$", C_HAB), ("Ostwald", "$HNO_3$", C_OST), ("Contact", "$H_2SO_4$", C_CON)]
        slots, sockets = VGroup(), VGroup()
        for k, (nm, prod, col) in enumerate(spec):
            y = (1.65, 0.0, -1.65)[k]
            fac = factory(col, 1.15, 2).move_to([5.6, y, 0])
            lab = VGroup(lat(nm, 34, color=col, weight=BOLD), MathTex(r"\to", font_size=40, color=DIM), tx(prod, col, 38)
                         ).arrange(RIGHT, buff=0.15)
            lab.move_to([0.9 + lab.width / 2, y, 0])
            sock = DashedVMobject(RoundedRectangle(corner_radius=0.14, width=2.0, height=0.9, stroke_color=col,
                                                   stroke_width=3), num_dashes=28).move_to([-1.4, y, 0])
            ln = DashedLine([-0.3, y, 0], [lab.get_left()[0] - 0.15, y, 0], color=col, stroke_width=2,
                            dash_length=0.08)
            slots.add(VGroup(fac, lab, ln))
            sockets.add(sock)
        tiles = {}
        for (key, content), y in zip((("V", "$V_2O_5$"), ("Pt", None), ("CuO", "CuO"), ("Fe", "Fe")),
                                     (1.8, 0.6, -0.6, -1.8)):
            if key == "Pt":
                content = VGroup(gauze_icon(0.45, INK), tx("Pt", INK, 42)).arrange(RIGHT, buff=0.15)
            tiles[key] = cat_chip(content, INK, 2.0, 0.9, 46).move_to([-5.0, y, 0])
            tiles[key][0].set_fill(C_CARD, 1)
        lt = am("catalysts", 26, color=DIM).next_to(tiles["V"], UP, buff=0.2)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(slots), FadeIn(sockets), FadeIn(lt),
                  LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in tiles.values()], lag_ratio=0.1),
                  run_time=0.5)
        for key, k, mk in (("Fe", 0, "አይረን"), ("Pt", 1, "ፕላቲነም"), ("V", 2, "ቫናዲየም")):
            c.until(self.at(c, mk) + 0.1)
            col = spec[k][2]
            t = tiles[key]
            self.sfx("whoosh", -14)
            self.play(t.animate(path_arc=-0.6 if k != 1 else 0).move_to(sockets[k]), run_time=0.55)
            self.sfx("pop", -6)
            self.play(t[0].animate.set_stroke(col, 5).set_fill("#111827", 1), t[1].animate.set_color(col),
                      Flash(t, color=col, line_length=0.25, flash_radius=1.0), FadeOut(sockets[k]),
                      puff(slots[k][0], col), slots[k][2].animate.set_stroke(opacity=1).set_color(col), run_time=0.5)
        # CuO is left over: no factory wants it
        cu = tiles["CuO"]
        self.sfx("boing", -12)
        self.play(Wiggle(cu), cu.animate.set_opacity(0.45), run_time=max(0.3, min(0.7, c.left(0.5))))
        nm = am("ፋብሪካ የለውም", 24, color=C_CU).next_to(cu, DOWN, buff=0.12)
        self.play(FadeIn(nm), run_time=max(1 / 30, min(0.4, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ tip card
    def beat_tip(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        a1 = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=DIM, stroke_width=5)
        a2 = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=DIM, stroke_width=5)
        a3 = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=DIM, stroke_width=5)
        r1l = VGroup(tx("$NH_3$", C_HAB, 40), am("ለመስራት", 34)).arrange(RIGHT, buff=0.15)
        fe = cat_chip("Fe", C_HAB, 1.3, 0.75, 44)
        r2l = VGroup(tx("$NH_3$", C_HAB, 40), am("ን ለማቃጠል", 34)).arrange(RIGHT, buff=0.1)
        pt = cat_chip(VGroup(gauze_icon(0.42), tx("Pt", C_OST, 44)).arrange(RIGHT, buff=0.12), C_OST, 1.6, 0.75)
        hn = tx("$HNO_3$", C_OST, 44)
        r1 = VGroup(r1l, a1, fe).arrange(RIGHT, buff=0.3)
        r2 = VGroup(r2l, a2, pt, a3, hn).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            r2 = VGroup(VGroup(r2l, a2, pt).arrange(RIGHT, buff=0.3), VGroup(a3, hn).arrange(RIGHT, buff=0.3)
                        ).arrange(DOWN, buff=0.25, aligned_edge=RIGHT)
        mn = lat("“Platinum for nitric”", 34, color=C_OST, slant=ITALIC)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        content = VGroup(head, rows, mn).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.1 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        m1, m2, m3, m4 = ("አሞኒያ ለመስራት", "አይረን", "አሞኒያን", "ፕላቲነም") if not short else \
            ("አሞኒያ", "አይረን", "ለማቃጠል", "ፕላቲነም")
        c.until(self.at(c, m1))
        self.play(FadeIn(r1l, shift=RIGHT * 0.2), run_time=0.4)
        c.until(self.at(c, m2))
        self.sfx("pop", -10)
        self.play(GrowArrow(a1), FadeIn(fe, scale=0.6), run_time=0.45)
        c.until(self.at(c, m3))
        self.play(FadeIn(r2l, shift=RIGHT * 0.2), run_time=0.4)
        c.until(self.at(c, m4))
        self.sfx("ding", -10)
        self.play(GrowArrow(a2), FadeIn(pt, scale=0.6), run_time=max(0.2, min(0.45, c.left(0.3))))
        self.play(GrowArrow(a3), FadeIn(hn, shift=RIGHT * 0.2), run_time=max(0.2, min(0.4, c.left(0.35))))
        self.play(FadeIn(mn, shift=UP * 0.1), Circumscribe(pt, color=C_OST), run_time=max(0.2, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_tt_map(self, c):
        F = self.F = self.build_map(("Haber", "Ostwald"))
        h, o = F["Haber"], F["Ostwald"]
        self.show_factory(h, c.t(0.06))
        self.play(Write(h.eq), run_time=0.8)
        c.until(self.at(c, "አይረን"))
        self.set_catalyst(h, "Fe", 0.5)
        c.until(self.at(c, "ከዚያ"))
        p, tr, dots, lab = self.map_pipe(F)
        self.add(tr)
        self.sfx("whoosh", -12)
        self.play(Create(p), FadeIn(lab), run_time=0.45)
        self.add(dots)
        self.show_factory(o, 0.4)
        self.play(Write(o.eq), run_time=0.7)
        self.play(Indicate(o.chip[1], color=C_BAD, scale_factor=1.25), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"A": [am("ምንም ፋብሪካ የለውም", s, color=INK)],
            "B": [factory(C_HAB, 0.5, 1.5), am("Haber → NH₃", s, color=INK)],
            "C": [factory(C_CON, 0.5, 1.5), am("Contact → H₂SO₄", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            c.until(self.at(c, "ካታሊስት"))
            self.play(LaggedStart(*[Indicate(g, color=C_OST, scale_factor=1.15) for g in self.q_hl], lag_ratio=0.3),
                      run_time=max(0.3, c.left(0.6)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("map") as c:
            self.clear(c.t(0.05))
            self.beat_map(c)
        with self.cue("haber") as c:
            self.beat_haber(c)
        with self.cue("pipe") as c:
            self.beat_pipe(c)
        with self.cue("contact") as c:
            self.beat_contact(c)
        with self.cue("gauze") as c:
            self.clear(c.t(0.05))
            self.beat_converter(c)
        with self.cue("atoms") as c:
            self.clear(c.t(0.05))
            self.beat_atoms(c)
        with self.cue("acid") as c:
            self.clear(c.t(0.05))
            self.beat_acid(c)
        with self.cue("match") as c:
            self.clear(0.3)
            self.beat_match(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips())
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Haber → NH₃ · catalyst Fe",
                                "Ostwald → HNO₃ · catalyst Pt",
                                "Contact → H₂SO₄ · catalyst V₂O₅"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "Reaction rate · የምላሽ ፍጥነት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(LaggedStart(*[Indicate(g, color=C_OST, scale_factor=1.1) for g in self.q_hl], lag_ratio=0.2),
                      run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_map") as c:
            self.clear(c.t(0.04))
            self.beat_tt_map(c)
        with self.cue("tt_gauze") as c:
            self.clear(c.t(0.04))
            self.beat_converter(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, short=True)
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
