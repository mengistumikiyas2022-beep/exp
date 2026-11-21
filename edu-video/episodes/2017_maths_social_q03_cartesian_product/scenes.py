"""2017 E.C. Maths (Social Science) · Question 3 — which Cartesian product is correct?  (answer D, no published key)

    A = {1, 2},  B = {1, 3}
    A  B×A = {(1,1),(3,1),(1,2),(3,2),(2,3)}   5 pairs; (2,3) is not in B×A (2 ∉ B, 3 ∉ A)
    B  B×B = {(1,1),(1,3),(3,3),(2,3)}         4 pairs, but (2,3) ∉ B×B (2 ∉ B) and (3,1) is missing
    C  A×B = {(1,1),(1,3),(2,1),(2,3),(3,2)}   5 pairs; (3,2) is not in A×B (3 ∉ A, 2 ∉ B)
    D  A×A = {(1,1),(2,2),(2,1),(1,2)}         = {(1,1),(1,2),(2,1),(2,2)} exactly  <- correct (listing order is irrelevant)

What the animation shows:
    * every ordered pair is a little two-seat car: seat 1 (orange) takes an element of the FIRST set, seat 2 (blue)
      an element of the SECOND set.
    * a parking grid: first set's elements down the side (orange), second set's across the top (blue). Every cell is
      one ordered pair, so the Cartesian product is exactly the cells: n(A×B) = n(A)·n(B) = 2·2 = 4.
    * the quick check: any option listing 5 pairs is wrong at once (A, C).
    * each option's cars fly from the option text into the right grid: a pair with no cell (an "intruder") hits the
      fence and bounces off in red; for B the cell (3,1) stays empty; D's four cars fill all four cells.
    * set braces { } ignore listing order, pair brackets ( ) do not: (1,2) ≠ (2,1).
Colour code: first element / first set -> orange · second element / second set -> blue · fits -> green · intruder -> red.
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

C1 = "#FB923C"      # first element / first set (rows, seat 1)
C2 = "#38BDF8"      # second element / second set (columns, seat 2)
C_OK = C_GOOD       # a pair that has its cell
C_X = C_BAD         # intruder / missing pair
CAR = "#E2E8F0"
INKD = "#0B1220"

SETS = {"A": [1, 2], "B": [1, 3]}

_vs.SUB_COLOURS += [(r"\(2, 3\)|\(3, 2\)|\(3, 1\)", C_X), (r"Cartesian product", C_ACC)]

VERDICT = {"A": False, "B": False, "C": False, "D": True}


# ---------------------------------------------------------------- option text as MathTex with addressable pairs
def parse_opt(text):
    m = re.search(r"\$(.+?)\$", text).group(1)
    lhs, rhs = m.split("=", 1)
    f, s = re.findall(r"[AB]", lhs)
    pairs = [(int(a), int(b)) for a, b in re.findall(r"\((\d),(\d)\)", rhs)]
    return f, s, pairs


def set_body(text, fs, split=False, color=INK):
    """the option's maths exactly as printed (incl. the final full stop); .pairs = one glyph group per listed pair."""
    f, s, pairs = parse_opt(text)
    lhs = [f, r"\times", s, "="]
    rhs = [r"\{"]
    for k, (a, b) in enumerate(pairs):
        if k:
            rhs.append(",")
        rhs.append(f"({a},{b})")
    rhs += [r"\}", "."]
    if split:
        lm = MathTex(*lhs, font_size=fs, color=color)
        rm = MathTex(*rhs, font_size=fs, color=color)
        g = VGroup(lm, rm).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        g.pairs = VGroup(*[rm[1 + 2 * k] for k in range(len(pairs))])
    else:
        mm = MathTex(*lhs, *rhs, font_size=fs, color=color)
        g = VGroup(mm)
        g.pairs = VGroup(*[mm[5 + 2 * k] for k in range(len(pairs))])
    g.info = (f, s, pairs)
    return g


def role_colour(body):
    for p in body.pairs:
        p[1].set_color(C1)
        p[3].set_color(C2)


def opt_label(letter, fs, split=False):
    body = set_body(Q["options"][letter], fs, split)
    role_colour(body)
    lt = lat(letter, fs * 0.9, color=C_ACCENT, weight=BOLD)
    g = VGroup(lt, body).arrange(RIGHT, buff=0.3)
    lt.align_to(body, UP).shift(DOWN * 0.04)
    g.body = body
    return g


# ---------------------------------------------------------------- the two-seat car
def car(a, b, w=1.3, body=CAR):
    """facing left; seat 1 (front, orange) holds the first element, seat 2 (blue) the second."""
    h = w * 0.36
    base = RoundedRectangle(corner_radius=h * 0.4, width=w, height=h, fill_color=body, fill_opacity=1,
                            stroke_color=INKD, stroke_width=2.5)
    cab = RoundedRectangle(corner_radius=h * 0.35, width=w * 0.68, height=h * 1.0, fill_color=body, fill_opacity=1,
                           stroke_color=INKD, stroke_width=2.5)
    cab.next_to(base, UP, buff=-h * 0.32).shift(RIGHT * w * 0.04)
    s1 = Circle(radius=h * 0.37, fill_color=C1, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
    s2 = Circle(radius=h * 0.37, fill_color=C2, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
    s1.move_to(cab.get_center() + LEFT * w * 0.15 + UP * h * 0.08)
    s2.move_to(cab.get_center() + RIGHT * w * 0.15 + UP * h * 0.08)
    d1 = MathTex(str(a), color=INKD).scale_to_fit_height(h * 0.42).move_to(s1)
    d2 = MathTex(str(b), color=INKD).scale_to_fit_height(h * 0.42).move_to(s2)
    wheels = VGroup(*[Circle(radius=h * 0.3, fill_color="#111827", fill_opacity=1, stroke_color="#94A3B8",
                             stroke_width=2.5).move_to(base.get_bottom() + RIGHT * x * w) for x in (-0.28, 0.28)])
    light = Dot(base.get_left() + RIGHT * 0.06 * w + UP * h * 0.08, radius=h * 0.11, color=C_ACC)
    g = VGroup(cab, base, wheels, light, s1, s2, d1, d2)
    g.shell, g.seats, g.digits, g.pair = VGroup(cab, base), VGroup(s1, s2), VGroup(d1, d2), (a, b)
    return g.set_z_index(8)


# ---------------------------------------------------------------- the parking grid  (first set ↓, second set →)
class PGrid:
    def __init__(self, f, s, center, cw=1.7, ch=1.05, fs=40):
        self.f, self.s = f, s
        self.rows, self.cols = SETS[f], SETS[s]
        self.cw, self.ch = cw, ch
        nR, nC = len(self.rows), len(self.cols)
        x0, y0 = -(nC - 1) * cw / 2, (nR - 1) * ch / 2
        self.cells = {}
        cg = VGroup()
        for i, a in enumerate(self.rows):
            for j, b in enumerate(self.cols):
                r = Rectangle(width=cw, height=ch, stroke_color="#475569", stroke_width=2.5, fill_color=C_PANEL,
                              fill_opacity=1).move_to([x0 + j * cw, y0 - i * ch, 0])
                self.cells[(a, b)] = r
                cg.add(r)
        lx, ty = x0 - cw / 2 - 0.36, y0 + ch / 2 + 0.34
        self.rl = VGroup(*[MathTex(str(a), font_size=fs, color=C1).move_to([lx, y0 - i * ch, 0])
                           for i, a in enumerate(self.rows)])
        self.cl = VGroup(*[MathTex(str(b), font_size=fs, color=C2).move_to([x0 + j * cw, ty, 0])
                           for j, b in enumerate(self.cols)])
        corner = MathTex(f, r"\times", s, font_size=fs * 0.95)
        corner[0].set_color(C1)
        corner[2].set_color(C2)
        corner.move_to([lx, ty, 0])
        if corner.get_right()[0] > x0 - cw / 2 - 0.08:
            corner.shift(LEFT * (corner.get_right()[0] - (x0 - cw / 2 - 0.08)))
        self.corner = corner
        self.grid = cg
        self.fence = Rectangle(width=nC * cw, height=nR * ch, stroke_color=INK, stroke_width=4).move_to(cg)
        self.mob = VGroup(cg, self.fence, self.rl, self.cl, corner).shift(np.array(center, dtype=float))

    def has(self, p):
        return p in self.cells

    def car_w(self):
        return min(self.cw * 0.74, self.ch * 1.25)


def tagbox(content, color, fill=BG):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + 0.34, height=content.height + 0.24,
                           stroke_color=color, stroke_width=2.5, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box)).set_z_index(12)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ---------------------------------------------------------------- question card (LaTeX stem, set options)
    def opt_rows(self, W, fs, letter_fs, split):
        rows = VGroup()
        for letter, text in Q["options"].items():
            lt = lat(letter, letter_fs, color=C_ACCENT, weight=BOLD)
            body = set_body(text, fs, split)
            if body.width > W - (1.45 if PORTRAIT else 1.7):
                body.scale_to_fit_width(W - (1.45 if PORTRAIT else 1.7))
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
            stem = texwrap(q["stem"], W, round(52 * k), hl=("Cartesian products ",))
            rows = self.opt_rows(W, round(58 * k), round(48 * k), False)
            card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3)
            stem.align_to(card, LEFT)
            card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
            self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
            self.q_hl = stem.hl
            return card
        # 9:16: the verbatim stem gets its own screen, then the options get the whole height
        stem = texwrap(q["stem"], W, 46, hl=("Cartesian products ",))
        self.q_stemcard = VGroup(badge, stem).arrange(DOWN, buff=0.45)
        stem.align_to(self.q_stemcard, LEFT)
        self.q_stemcard.move_to([L["cx"], 2.2, 0])
        head = texwrap(r"$A = \{1,2\}$, $B = \{1,3\}$: which Cartesian product is correct?", W, 36,
                       hl=("Cartesian product ",))
        rows = self.opt_rows(W, round(54 * k), round(48 * k), True)
        card = VGroup(head, rows).arrange(DOWN, buff=0.28)
        head.align_to(card, LEFT)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        self.q_head = head
        self.q_hl = stem.hl
        return card

    def reset_card(self):
        for row in self.opts:
            row.set_opacity(1)
            row[2].set_color(INK)
            row[0].set_stroke(DIM, width=2.5)

    # ---------------------------------------------------------------- car helpers
    def fly(self, cr, src, dest, s0=0.3):
        """animation: a tiny car born on the option's pair glyph drives (on an arc) to `dest` at full size."""
        cr.scale(s0).move_to(src.get_center())
        return cr.animate(path_arc=-0.7).scale(1 / s0).move_to(dest)

    def park(self, G, body, ks, rt=0.5, lag=0.25):
        """cars for listed pairs ks (indices into body.pairs) that DO have a cell: fly in, cell lights green."""
        cars, anims = VGroup(), []
        for k in ks:
            p = body.info[2][k]
            cr = car(*p, w=G.car_w())
            cars.add(cr)
            anims.append(AnimationGroup(self.fly(cr, body.pairs[k], G.cells[p].get_center()),
                                        G.cells[p].animate.set_fill(C_OK, opacity=0.22),
                                        body.pairs[k].animate.set_color(C_OK)))
        self.play(LaggedStart(*anims, lag_ratio=lag), run_time=rt)
        return cars

    def intrude(self, G, body, k, why, rt=0.6, away=None, below=PORTRAIT):
        """the listed pair k has no cell: its car hits the fence and bounces off in red."""
        p = body.info[2][k]
        cr = car(*p, w=G.car_w())
        w = cr.width
        glyph = body.pairs[k]
        hit = np.array([G.fence.get_right()[0] + w / 2 + 0.04, G.fence.get_y(), 0])
        self.play(self.fly(cr, glyph, hit), run_time=rt, rate_func=rush_into)
        self.sfx("boing", -8)
        cr.shell.set_fill(C_X)
        self.play(Flash(hit + LEFT * w / 2, color=C_X, num_lines=10, line_length=0.25, flash_radius=0.35),
                  G.fence.animate.set_stroke(C_X, width=7), Wiggle(cr, scale_value=1.12), glyph.animate.set_color(C_X),
                  run_time=0.45)
        away = away if away is not None else (RIGHT * 0.3 + DOWN * 1.2 if PORTRAIT else RIGHT * 0.8 + DOWN * 1.0)
        lab = tagbox(MathTex(why, font_size=30 if PORTRAIT else 32, color=C_X), C_X)
        strike = Line(glyph.get_corner(DL), glyph.get_corner(UR), color=C_X, stroke_width=4).set_z_index(5)
        self.sfx("wrong", -16)
        self.play(cr.animate.shift(away).rotate(-0.5).set_opacity(0.3), G.fence.animate.set_stroke(INK, width=4),
                  Create(strike), run_time=0.5, rate_func=rush_from)
        if below:   # under the grid, clear of the parked cars and of the bounced car
            lab.next_to(G.fence, DOWN, buff=0.22)
        else:       # above the hit point, right of the fence
            lab.next_to(hit, UP, buff=0.55)
            lab.set_x(max(lab.get_x(), G.fence.get_right()[0] + 0.1 + lab.width / 2))
        self.play(FadeIn(lab, scale=0.7), run_time=0.3)
        return VGroup(cr, lab, strike)

    def count_badge(self, n, ok, size=34):
        t = MathTex(str(n), font_size=size, color=C_OK if ok else C_X)
        mk = check_mark(r=0.16) if ok else x_mark(r=0.16)
        return VGroup(t, mk).arrange(RIGHT, buff=0.12)

    # ---------------------------------------------------------------- hook: does car (2,3) fit in B×A?
    def beat_hook(self, c):
        if PORTRAIT:
            G = PGrid("B", "A", [L["cx"] - 0.2, 1.0, 0], cw=1.55, ch=1.0, fs=40)
            title = VGroup(MathTex("(2,3)", font_size=60), am("ይገባል?", 56, weight=BOLD)).arrange(RIGHT, buff=0.3)
            title.move_to([L["cx"], 4.3, 0])
            start = np.array([4.8, 1.0, 0])
        else:
            G = PGrid("B", "A", [-1.6, -0.5, 0], cw=1.9, ch=1.15, fs=44)
            title = VGroup(MathTex("(2,3)", font_size=70), am("ይገባል?", 64, weight=BOLD)).arrange(RIGHT, buff=0.35)
            title.move_to([0, 3.15, 0])
            start = np.array([8.4, -0.5, 0])
        title[0][0][1].set_color(C1)
        title[0][0][3].set_color(C2)
        parked = VGroup(*[car(a, b, w=G.car_w()).move_to(G.cells[(a, b)]) for (a, b) in G.cells])
        for (a, b) in G.cells:
            G.cells[(a, b)].set_fill(C_OK, opacity=0.18)
        self.sfx("whoosh", -10)
        self.play(FadeIn(G.mob), LaggedStart(*[FadeIn(p, scale=0.6) for p in parked], lag_ratio=0.15), run_time=0.7)
        cr = car(2, 3, w=G.car_w() * 1.15).move_to(start)
        hit = np.array([G.fence.get_right()[0] + cr.width / 2 + 0.06, G.fence.get_y(), 0])
        self.add(cr)
        self.play(cr.animate.move_to(hit), FadeIn(title, shift=DOWN * 0.2), run_time=max(0.6, min(1.3, c.t(0.18))),
                  rate_func=rush_into)
        self.sfx("thud", -10)
        self.play(Wiggle(cr, scale_value=1.08, rotation_angle=0.03 * TAU), G.fence.animate.set_stroke(C_X, width=7),
                  run_time=0.5)
        c.until(self.at(c, "ሁለት ሶስት"))
        self.play(Indicate(cr.digits, color=C_ACC, scale_factor=1.4), Indicate(title[0], color=C_ACC), run_time=0.6)
        c.until(self.at(c, "ይገባል"))
        qm = lat("?", 84, color=C_ACC, weight=BOLD).next_to(cr, UP, buff=0.15)
        self.sfx("pop", -8)
        self.play(FadeIn(qm, scale=0.4), G.fence.animate.set_stroke(INK, width=4), run_time=0.35)
        self.play(Wiggle(qm, scale_value=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.hook = VGroup(G.mob, parked, cr, title, qm)

    # ---------------------------------------------------------------- question reading
    def beat_opts(self, c, marks, first):
        for i, mk in zip(range(first, first + 2), marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        if first == 2:
            self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- trap: C has the four right pairs; D looks shuffled
    def beat_trap(self, c):
        C, D = self.opts[2], self.opts[3]
        good = VGroup(*C[2].pairs[:4])
        unders = VGroup(*[Line(p.get_corner(DL) + DOWN * 0.07, p.get_corner(DR) + DOWN * 0.07, color=C_OK, stroke_width=5)
                          for p in good])
        t1 = tagbox(VGroup(lat("4", 28, color=C_OK, weight=BOLD), check_mark(r=0.15), am("ትክክል!", 24, color=INK, weight=BOLD)
                           ).arrange(RIGHT, buff=0.12), C_OK)
        t1.move_to([C[0].get_right()[0] - 0.4 - t1.width / 2, C[0].get_y(), 0])
        self.play(C[0].animate.set_stroke(C_ACC, width=5), Indicate(C[1], color=C_ACC, scale_factor=1.4), run_time=c.t(0.1))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[Create(u) for u in unders], lag_ratio=0.3), good.animate.set_color(C_OK), run_time=c.t(0.18))
        self.play(FadeIn(t1, shift=LEFT * 0.2), run_time=0.35)
        c.until(self.at(c, "ዲ ደግሞ"))
        mixed = VGroup(D[2].pairs[1], D[2].pairs[2])
        t2 = tagbox(am("የተዘበራረቀ?", 24, color=INK, weight=BOLD), C_ACC)
        t2.move_to([D[0].get_right()[0] - 0.4 - t2.width / 2, D[0].get_y(), 0])
        self.sfx("boing", -12)
        self.play(D[0].animate.set_stroke(C_ACC, width=5), mixed.animate.set_color(C_ACC), FadeIn(t2, shift=LEFT * 0.2),
                  run_time=0.5)
        self.play(Wiggle(mixed, scale_value=1.25), run_time=max(0.4, c.left(0.6)))

    # ---------------------------------------------------------------- definition: a two-seat car
    def beat_car(self, c):
        defn = MathTex(r"A \times B = \{(", "a", ",", "b", r")\ :\ ", "a", r"\in A,\ ", "b", r"\in B\}", font_size=50)
        for i in (1, 5):
            defn[i].set_color(C1)
        for i in (3, 7):
            defn[i].set_color(C2)
        defn.move_to([0, 3.1, 0])
        SA = MathTex("A", "=", r"\{", "1", ",", "2", r"\}", font_size=56, color=C1).move_to([-4.6, 0.9, 0])
        SB = MathTex("B", "=", r"\{", "1", ",", "3", r"\}", font_size=56, color=C2).move_to([-4.6, -1.0, 0])
        cr = car(1, 3, w=3.6).move_to([2.2, -0.2, 0])
        cr.digits.set_opacity(0)
        qs = VGroup(*[MathTex("?", font_size=56, color=INKD).move_to(s) for s in cr.seats]).set_z_index(9)
        l1 = am("1ኛ መቀመጫ", 28, color=C1, weight=BOLD).next_to(cr, LEFT, buff=0.3).set_y(cr.seats.get_y())
        l2 = am("2ኛ መቀመጫ", 28, color=C2, weight=BOLD).next_to(cr, RIGHT, buff=0.3).set_y(cr.seats.get_y())
        self.sfx("whoosh", -10)
        self.play(Write(defn), run_time=c.t(0.2))
        self.play(FadeIn(SA, shift=RIGHT * 0.2), FadeIn(SB, shift=RIGHT * 0.2), FadeIn(cr, shift=LEFT * 1.5), FadeIn(qs),
                  run_time=c.t(0.12))
        c.until(self.at(c, "የመጀመሪያው"))
        self.sfx("pop", -10)
        self.play(FadeIn(l1, shift=UP * 0.2), Indicate(defn[1], color=C1, scale_factor=1.4), run_time=0.4)
        self.play(TransformFromCopy(SA[3], cr.digits[0].copy().set_opacity(1), path_arc=-0.6), FadeOut(qs[0]),
                  Indicate(SA[3], color=C_ACC), run_time=0.7)
        cr.digits[0].set_opacity(1)
        c.until(self.at(c, "ሁለተኛው"))
        self.sfx("pop", -10)
        self.play(FadeIn(l2, shift=UP * 0.2), Indicate(defn[3], color=C2, scale_factor=1.4), run_time=0.4)
        self.play(TransformFromCopy(SB[5], cr.digits[1].copy().set_opacity(1), path_arc=-0.6), FadeOut(qs[1]),
                  Indicate(SB[5], color=C_ACC), run_time=0.7)
        cr.digits[1].set_opacity(1)
        pr = MathTex("(1,3)", font_size=64).next_to(cr, UP, buff=0.35)
        pr[0][1].set_color(C1)
        pr[0][3].set_color(C2)
        self.sfx("ding", -10)
        self.play(FadeIn(pr, shift=DOWN * 0.2), cr.animate.shift(LEFT * 0.25), run_time=max(0.3, min(0.6, c.left(0.5))),
                  rate_func=there_and_back)
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- the grid A×B: every cell is one pair
    def beat_grid(self, c, tiktok=False):
        if PORTRAIT:
            G = PGrid("A", "B", [L["cx"] + 0.25, 1.6, 0], cw=2.1, ch=1.3, fs=48)
            res = MathTex(r"A\times B = \{", "(1,1)", ",", "(1,3)", ",", "(2,1)", ",", "(2,3)", r"\}", font_size=36)
            res.move_to([L["cx"], 4.6, 0])
        else:
            G = PGrid("A", "B", [-2.4, -0.25, 0], cw=2.0, ch=1.25, fs=50)
            res = MathTex(r"A\times B = \{", "(1,1)", ",", "(1,3)", ",", "(2,1)", ",", "(2,3)", r"\}", font_size=52)
            res.move_to([0, 3.15, 0])
        fit(res)
        for i in (1, 3, 5, 7):
            res[i][1].set_color(C1)
            res[i][3].set_color(C2)
        self.G = G
        arrA = Arrow(G.rl.get_top() + UP * 0.1, G.rl.get_bottom() + DOWN * 0.1, buff=0, color=C1, stroke_width=6,
                     max_tip_length_to_length_ratio=0.15).next_to(G.rl, LEFT, buff=0.15)
        arrB = Arrow(G.cl.get_left() + LEFT * 0.1, G.cl.get_right() + RIGHT * 0.1, buff=0, color=C2, stroke_width=6,
                     max_tip_length_to_length_ratio=0.15).next_to(G.cl, UP, buff=0.12)
        self.play(Create(G.grid), Create(G.fence), FadeIn(G.corner), run_time=c.t(0.12 if not tiktok else 0.1))
        c.until(self.at(c, "የኤ" if not tiktok else "የመጀመሪያው"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.3) for m in G.rl], lag_ratio=0.3), GrowArrow(arrA),
                  Indicate(G.corner[0], color=C1, scale_factor=1.3), run_time=0.6)
        c.until(self.at(c, "የቢ" if not tiktok else "ሁለተኛው"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in G.cl], lag_ratio=0.3), GrowArrow(arrB),
                  Indicate(G.corner[2], color=C2, scale_factor=1.3), run_time=0.6)
        if not tiktok:
            c.until(self.at(c, "እያንዳንዱ"))
        cars, anims = VGroup(), []
        self.play(FadeIn(res[0]), FadeIn(res[-1]), run_time=0.25)
        for n, (a, b) in enumerate([(1, 1), (1, 3), (2, 1), (2, 3)]):
            cr = car(a, b, w=G.car_w()).move_to(G.cells[(a, b)])
            cars.add(cr)
            anims.append(AnimationGroup(FadeIn(cr, scale=0.4), G.cells[(a, b)].animate.set_fill(C_OK, opacity=0.2),
                                        Indicate(G.rl[0 if a == 1 else 1], color=C1),
                                        Indicate(G.cl[0 if b == 1 else 1], color=C2),
                                        FadeIn(res[1 + 2 * n], shift=UP * 0.2), FadeIn(res[2 + 2 * n]) if n < 3 else Wait(0.01)))
        self.sfx("pop", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.6), run_time=max(1.2, min(2.6, c.left(0.75))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.g_cars, self.g_arrows, self.g_res = cars, VGroup(arrA, arrB), res

    def beat_count(self, c):
        G = self.G
        bA = Brace(G.fence, RIGHT, color=C1, buff=0.15)
        bB = Brace(G.fence, DOWN, color=C2, buff=0.12)
        tA = MathTex("n(A) = 2", font_size=38, color=C1).next_to(bA, RIGHT, buff=0.12)
        tB = MathTex("n(B) = 2", font_size=38, color=C2).next_to(bB, DOWN, buff=0.1)
        N = ValueTracker(0)
        cnt = VGroup(am("ሳጥኖች", 30, weight=BOLD), self.readout("", N, "", decimals=0, color=C_OK, size=60)
                     ).arrange(DOWN, buff=0.15).move_to([4.4, 1.3, 0])
        f1 = MathTex(r"n(A\times B)", "=", "n(A)", r"\cdot", "n(B)", font_size=46).move_to([4.4, -0.35, 0])
        f1[2].set_color(C1)
        f1[4].set_color(C2)
        f2 = MathTex("=", "2", r"\cdot", "2", "=", "4", font_size=52).next_to(f1, DOWN, buff=0.3).align_to(f1[1], LEFT)
        f2[1].set_color(C1)
        f2[3].set_color(C2)
        f2[5].set_color(C_OK)
        self.sfx("whoosh", -12)
        self.play(GrowFromCenter(bA), FadeIn(tA), run_time=c.t(0.08))
        self.play(GrowFromCenter(bB), FadeIn(tB), FadeIn(cnt), run_time=c.t(0.08))
        cells = [G.cells[p] for p in [(1, 1), (1, 3), (2, 1), (2, 3)]]
        for k, cell in enumerate(cells):
            self.sfx("tick", -12)
            self.play(N.animate.set_value(k + 1), Indicate(self.g_cars[k], color=C_ACC, scale_factor=1.15),
                      cell.animate.set_fill(C_OK, opacity=0.35), run_time=max(0.25, min(0.45, c.t(0.06))))
        c.until(self.at(c, "ብዛቱ"))
        self.play(Write(f1), run_time=c.t(0.18))
        self.sfx("ding", -10)
        self.play(FadeIn(f2, shift=UP * 0.2), run_time=0.5)
        box = SurroundingRectangle(VGroup(f1, f2), color=C_ACC, buff=0.2, corner_radius=0.12)
        self.play(Create(box), Indicate(cnt[1], color=C_OK), run_time=max(0.3, c.left(0.6)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- quick check: count must be 4
    def mini_rows(self, fs, x_left, ys, split=False):
        rows = VGroup()
        for letter, y in zip("ABCD", ys):
            g = opt_label(letter, fs, split)
            g.move_to([0, y, 0]).align_to([x_left, 0, 0], LEFT)
            rows.add(g)
        return rows

    def beat_quick(self, c, tiktok=False):
        if PORTRAIT:
            head = VGroup(am("ፈጣን ፍተሻ", 40, weight=BOLD, color=C_ACC), MathTex(r"n = 2\cdot 2 = 4", font_size=44)
                          ).arrange(RIGHT, buff=0.3).move_to([L["cx"], 4.9, 0])
            rows = self.mini_rows(30, -3.45, [3.9, 2.75, 1.6, 0.45], split=True)
            bx = 2.45
        else:
            head = VGroup(am("ፈጣን ፍተሻ", 46, weight=BOLD, color=C_ACC), MathTex(r"n = 2\cdot 2 = 4", font_size=50)
                          ).arrange(RIGHT, buff=0.4).move_to([0, 3.2, 0])
            rows = self.mini_rows(40, -6.0, [2.0, 0.85, -0.3, -1.45])
            bx = 5.4
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.15),
                  run_time=c.t(0.14 if not tiktok else 0.1))
        badges = VGroup()
        sweeps = []
        for r in rows:
            n = len(r.body.pairs)
            b = self.count_badge(n, n == 4, 40 if not PORTRAIT else 34).move_to([bx, r.get_y(), 0])
            b[1].set_opacity(0)
            badges.add(b)
            sweeps.append(Succession(LaggedStart(*[Indicate(p, color=C_ACC, scale_factor=1.25) for p in r.body.pairs],
                                                 lag_ratio=0.35, run_time=0.9), FadeIn(b[0], scale=0.5, run_time=0.2)))
        self.sfx("tick", -12)
        self.play(LaggedStart(*sweeps, lag_ratio=0.3), run_time=max(1.4, min(2.6, self.at(c, "አምስት") - c.elapsed - 0.1))
                  if not tiktok else 1.4)
        if not tiktok:
            c.until(self.at(c, "ምርጫ ኤ"))
        bad = [0, 2]
        self.sfx("wrong", -12)
        anims = []
        for i in bad:
            ne = MathTex(r"\neq 4", font_size=34, color=C_X).next_to(badges[i], RIGHT, buff=0.1)
            if PORTRAIT:
                ne = VGroup()
            anims += [badges[i][1].animate.set_opacity(1), rows[i].animate.set_opacity(0.35), FadeIn(ne),
                      Indicate(badges[i][0], color=C_X, scale_factor=1.5)]
        self.play(*anims, run_time=0.6)
        strikes = VGroup(*[Line(rows[i].get_left() + LEFT * 0.1, rows[i].get_right() + RIGHT * 0.1, color=C_X,
                                stroke_width=5) for i in bad])
        self.play(Create(strikes), run_time=0.4)
        for i in (1, 3):
            badges[i][1].set_opacity(0)
        qB = MathTex("?", font_size=40, color=C_ACC).next_to(badges[1], RIGHT, buff=0.12)
        qD = qB.copy().next_to(badges[3], RIGHT, buff=0.12)
        self.play(FadeIn(qB, scale=0.5), FadeIn(qD, scale=0.5), run_time=max(1 / 30, min(0.5, c.left(0.5))))
        self.wait(max(1 / 30, c.left(0.5)))
        self.q_rows = rows

    # ---------------------------------------------------------------- A and C: the 5th car is an intruder
    def beat_chkAC(self, c):
        grids, labels = [], []
        for letter, x in (("A", -3.6), ("C", 3.4)):
            f, s, pairs = parse_opt(Q["options"][letter])
            G = PGrid(f, s, [x, -0.85, 0], cw=1.6, ch=1.02, fs=40)
            lb = opt_label(letter, 40, split=True).move_to([x - 0.3, 2.45, 0])
            fit(lb, 6.2)
            grids.append(G)
            labels.append(lb)
        self.play(*[FadeIn(G.mob) for G in grids], *[FadeIn(lb, shift=DOWN * 0.2) for lb in labels], run_time=c.t(0.1))
        self.sfx("whoosh", -14)
        for G, lb in zip(grids, labels):
            ks = [k for k, p in enumerate(lb.body.info[2]) if G.has(p)]
            self.park(G, lb.body, ks, rt=1.0, lag=0.2)
        c.until(self.at(c, "ኤ ላይ"))
        self.intrude(grids[0], labels[0].body, 4, r"2\notin B,\ 3\notin A", away=RIGHT * 0.5 + DOWN * 1.3, below=True)
        c.until(self.at(c, "ሲ ላይ"))
        self.intrude(grids[1], labels[1].body, 4, r"3\notin A,\ 2\notin B", away=RIGHT * 0.4 + DOWN * 1.3, below=True)
        c.until(self.at(c, "ቦታ"))
        self.play(*[Indicate(G.fence, color=C_X) for G in grids], run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- B: right count, wrong pairs
    def beat_chkB(self, c, tiktok=False):
        if PORTRAIT:
            G = PGrid("B", "B", [L["cx"] + 0.1, 0.9 if not tiktok else 0.4, 0], cw=1.75, ch=1.1, fs=40)
            lb = opt_label("B", 40, split=True).move_to([L["cx"], 3.4 if not tiktok else 2.75, 0])
        else:
            G = PGrid("B", "B", [-2.6, -0.7, 0], cw=1.8, ch=1.1, fs=42)
            lb = opt_label("B", 40).move_to([0, 2.6, 0])
        fit(lb)
        self.play(FadeIn(G.mob), FadeIn(lb, shift=DOWN * 0.2), run_time=c.t(0.08) if not tiktok else 0.4)
        self.sfx("whoosh", -14)
        self.park(G, lb.body, [0, 1, 2], rt=1.0 if not tiktok else 0.8, lag=0.25)
        if not tiktok:
            ok4 = VGroup(am("ብዛቱ", 30, weight=BOLD), MathTex("4 = 4", font_size=44, color=C_OK), check_mark(r=0.18)
                         ).arrange(RIGHT, buff=0.2).move_to([3.9, 0.6, 0])
            self.play(FadeIn(ok4, shift=LEFT * 0.2), run_time=0.4)
            c.until(self.at(c, "ግን"))
        else:
            c.until(self.at(c, "ቢ ላይ"))
        self.intrude(G, lb.body, 3, r"2\notin B")
        if tiktok:
            return VGroup(G.mob, lb)
        c.until(self.at(c, "ሶስት አንድ"))
        cell = G.cells[(3, 1)]
        dash = DashedVMobject(SurroundingRectangle(cell, buff=-0.06, color=C_X, stroke_width=5), num_dashes=24)
        ghost = car(3, 1, w=G.car_w()).move_to(cell).set_opacity(0.3)
        miss = tagbox(VGroup(MathTex("(3,1)", font_size=34, color=C_X), am("የት ነው?", 26, color=INK, weight=BOLD)
                             ).arrange(RIGHT, buff=0.15), C_X).next_to(G.fence, DOWN, buff=0.25).align_to(G.fence, LEFT)
        self.sfx("pop", -10)
        self.play(Create(dash), FadeIn(ghost), FadeIn(miss, shift=UP * 0.2), cell.animate.set_fill(C_X, opacity=0.15),
                  run_time=0.6)
        self.play(ghost.animate.set_opacity(0.6), rate_func=there_and_back, run_time=max(0.4, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- D: all four fit and fill A×A
    def beat_chkD(self, c):
        T = ValueTracker(0)
        if PORTRAIT:
            G = PGrid("A", "A", [L["cx"] + 0.2, 1.05, 0], cw=2.0, ch=1.25, fs=44)
            lb = opt_label("D", 42, split=True).move_to([L["cx"], 4.25, 0])
            ctr_pos = [L["cx"], -1.45, 0]
        else:
            G = PGrid("A", "A", [-2.5, -0.6, 0], cw=2.0, ch=1.2, fs=46)
            lb = opt_label("D", 44).move_to([0, 2.65, 0])
            ctr_pos = [3.9, 0.0, 0]
        fit(lb)
        ctr = VGroup(am("ቦታ ያገኙ", 30, weight=BOLD), self.readout("", T, "/ 4", decimals=0, color=C_OK, size=54)
                     ).arrange(RIGHT if PORTRAIT else DOWN, buff=0.25).move_to(ctr_pos)
        self.play(FadeIn(G.mob), FadeIn(lb, shift=DOWN * 0.2), FadeIn(ctr), run_time=c.t(0.12))
        c.until(self.at(c, "አራቱም"))
        cars = VGroup()
        for k, p in enumerate(lb.body.info[2]):
            cr = car(*p, w=G.car_w())
            cars.add(cr)
            self.sfx("pop", -12)
            self.play(self.fly(cr, lb.body.pairs[k], G.cells[p].get_center()),
                      G.cells[p].animate.set_fill(C_OK, opacity=0.25), lb.body.pairs[k].animate.set_color(C_OK),
                      T.animate.set_value(k + 1), run_time=0.5)
        c.until(self.at(c, "አራቱንም"))
        self.sfx("sparkle", -8)
        self.play(*[G.cells[p].animate.set_fill(C_OK, opacity=0.5) for p in G.cells], G.fence.animate.set_stroke(C_OK, width=7),
                  Flash(G.fence.get_center(), color=C_OK, num_lines=16, flash_radius=G.fence.width / 2 + 0.2,
                        line_length=0.4), run_time=0.6)
        ok = check_mark(r=0.3).next_to(ctr, RIGHT if not PORTRAIT else RIGHT, buff=0.2)
        self.play(FadeIn(ok, scale=0.5), Indicate(ctr[1], color=C_OK), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- order: { } ignores it, ( ) does not
    def beat_order(self, c):
        src = MathTex(r"\{", "(1,1)", ",", "(2,2)", ",", "(2,1)", ",", "(1,2)", r"\}", font_size=58).move_to([0, 2.9, 0])
        dst = MathTex("=", r"\{", "(1,1)", ",", "(1,2)", ",", "(2,1)", ",", "(2,2)", r"\}", font_size=58)
        dst.next_to(src, DOWN, buff=0.35).shift(LEFT * (dst[0].get_center()[0] - src.get_left()[0] + 0.55))
        for m in (src, dst):
            for sub in m:
                if len(sub) == 5:
                    sub[1].set_color(C1)
                    sub[3].set_color(C2)
        ok = tagbox(VGroup(am("{ } ውስጥ ቅደም ተከተል አይቆጠርም", 28, weight=BOLD), check_mark(r=0.16)).arrange(RIGHT, buff=0.15),
                    C_OK).move_to([0, 0.75, 0])
        self.play(FadeIn(src, shift=DOWN * 0.2), run_time=c.t(0.08))
        moves = [(1, 2), (3, 8), (5, 6), (7, 4)]   # src index -> dst index
        self.sfx("whoosh", -12)
        self.play(FadeIn(VGroup(dst[0], dst[1], dst[3], dst[5], dst[7], dst[9])),
                  *[TransformFromCopy(src[a], dst[b], path_arc=-0.9) for a, b in moves], run_time=c.t(0.22))
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.8), run_time=0.4)
        c.until(self.at(c, "በጥንድ"))
        c12 = car(1, 2, w=2.4).move_to([-2.6, -1.25, 0])
        c21 = car(1, 2, w=2.4).move_to([2.6, -1.25, 0])
        ne = MathTex(r"\neq", font_size=90, color=C_X).move_to([0, -1.25, 0])
        p12 = MathTex("(1,2)", font_size=48).next_to(c12, UP, buff=0.2)
        p21 = MathTex("(2,1)", font_size=48).next_to(c21, UP, buff=0.2)
        for p in (p12, p21):
            p[0][1].set_color(C1)
            p[0][3].set_color(C2)
        self.play(FadeIn(c12, shift=RIGHT * 0.4), FadeIn(c21, shift=LEFT * 0.4), FadeIn(p12), run_time=0.5)
        d1, d2 = c21.digits
        self.sfx("pop", -10)
        self.play(d1.animate(path_arc=PI).move_to(d2.get_center()), d2.animate(path_arc=PI).move_to(d1.get_center()),
                  FadeIn(p21), run_time=0.7)
        tag2 = tagbox(am("( ) ውስጥ ቅደም ተከተል ይቆጠራል", 28, weight=BOLD), C_X).next_to(ne, DOWN, buff=0.6)
        self.sfx("boing", -12)
        self.play(FadeIn(ne, scale=0.5), FadeIn(tag2, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- tip
    def beat_tip(self, c):
        l1 = VGroup(am("① ቁጠሩ፦", 36, weight=BOLD, color=C_ACC), MathTex(r"n(A)\cdot n(B)", font_size=46)
                    ).arrange(RIGHT, buff=0.25)
        l1[1][0][:4].set_color(C1)
        l1[1][0][5:].set_color(C2)
        pr = MathTex("(", "a", ",", "b", ")", font_size=46)
        pr[1].set_color(C1)
        pr[3].set_color(C2)
        l2 = VGroup(am("② ", 36, weight=BOLD, color=C_ACC), pr,
                    am("፦ a ከ 1ኛው set፣ b ከ 2ኛው set", 32, weight=BOLD)).arrange(RIGHT, buff=0.15)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for b, mk in zip(content[1:], ("መጀመሪያ", "ከዚያ")):
            c.until(self.at(c, mk))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=min(0.6, c.left(0.4)))
        self.play(Circumscribe(content[2], color=C_ACC), run_time=max(1 / 30, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ---------------------------------------------------------------- TikTok: quick count + B's intruder
    def beat_tt_check(self, c):
        letters = "ABCD"
        chips = VGroup()
        for i, L_ in enumerate(letters):
            n = len(parse_opt(Q["options"][L_])[2])
            t = VGroup(lat(L_, 44, color=C_ACCENT, weight=BOLD), MathTex(str(n), font_size=52,
                                                                         color=C_X if n != 4 else INK)).arrange(RIGHT, buff=0.15)
            chips.add(tagbox(t, C_X if n != 4 else DIM, fill=C_CARD))
        chips.arrange(RIGHT, buff=0.22).move_to([L["cx"], 4.9, 0])
        fit(chips)
        self.play(LaggedStart(*[FadeIn(ch, scale=0.7) for ch in chips], lag_ratio=0.2), run_time=0.8)
        xs = VGroup()
        for i in (0, 2):
            xs.add(x_mark(r=0.18).move_to(chips[i].get_corner(UR)).set_z_index(14))
        self.sfx("wrong", -12)
        self.play(FadeIn(xs, scale=0.5), chips[0].animate.set_opacity(0.45), chips[2].animate.set_opacity(0.45),
                  run_time=0.5)
        c.until(self.at(c, "ቢ ላይ") - 1.4)
        self.beat_chkB(c, tiktok=True)
        self.wait(max(1 / 30, c.left(0.5)))


def why_chips():
    s = 22 if PORTRAIT else 24
    m = 30 if PORTRAIT else 32
    return {"A": [MathTex("(2,3)", font_size=m, color=C_X), am("ትርፍ · 5 pairs", s, color=INK)],
            "B": [MathTex("(3,1)", font_size=m, color=C_X), am("ጠፍቷል", s, color=INK)],
            "C": [MathTex("(3,2)", font_size=m, color=C_X), am("ትርፍ · 5 pairs", s, color=INK)]}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=())
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "ካርቴዢያን"))
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:
            self.beat_opts(c, ("ምርጫ ኤ", "ምርጫ ቢ"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ምርጫ ሲ", "ምርጫ ዲ"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("car") as c:
            self.clear(c.t(0.05))
            self.beat_car(c)
        with self.cue("grid") as c:
            self.clear(c.t(0.05))
            self.beat_grid(c)
        with self.cue("count") as c:
            self.beat_count(c)
        with self.cue("quick") as c:
            self.clear(c.t(0.05))
            self.beat_quick(c)
        with self.cue("chkAC") as c:
            self.clear(c.t(0.05))
            self.beat_chkAC(c)
        with self.cue("chkB") as c:
            self.clear(c.t(0.05))
            self.beat_chkB(c)
        with self.cue("chkD") as c:
            self.clear(c.t(0.05))
            self.beat_chkD(c)
        with self.cue("order") as c:
            self.clear(c.t(0.05))
            self.beat_order(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.3)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["(a, b)፦ a ከ A፣ b ከ B",
                                "n(A × B) = n(A) · n(B)",
                                "{ } ውስጥ ቅደም ተከተል አይቆጠርም"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "cofactor · matrix")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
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

    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=())
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), Write(self.q_stem), run_time=c.t(0.22))
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.15), run_time=c.t(0.08))
            self.play(FadeOut(self.q_stemcard, shift=UP * 0.4), run_time=c.t(0.05))
            self.play(FadeIn(self.q_head, shift=UP * 0.3), run_time=c.t(0.04))
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in self.opts], lag_ratio=0.3), run_time=c.t(0.2))
            self.wait(max(1 / 30, c.left(0.1)))
        with self.cue("tt_pause", subtitle=False) as c:
            self.beat_countdown(c)
        with self.cue("tt_grid") as c:
            self.clear(0.3)
            self.beat_grid(c, tiktok=True)
            f = MathTex(r"n(A)\cdot n(B) = 2\cdot 2 = 4", font_size=42).next_to(self.G.fence, DOWN, buff=0.45)
            f.set_x(L["cx"])
            c.until(self.at(c, "ሁለት ጊዜ"))
            self.sfx("ding", -10)
            self.play(Write(f), run_time=max(0.4, min(1.0, c.left(0.6))))
        with self.cue("tt_check") as c:
            self.clear(c.t(0.04))
            self.beat_tt_check(c)
        with self.cue("chkD") as c:
            self.clear(c.t(0.05))
            self.beat_chkD(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "D", VERDICT)
            box = self.opts[3][0]   # the kit hangs the tag over row C here; tuck it under row D instead
            self.play(self.answer_tag.animate.next_to(box, DOWN, buff=0.08).align_to(box, RIGHT).shift(LEFT * 0.3),
                      run_time=0.25)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 4", 60, weight=BOLD, color=C_ACCENT)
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
