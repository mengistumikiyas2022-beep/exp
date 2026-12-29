"""2017 E.C. Biology · Question 9 — which students test exhaled air for water vapour and for carbon dioxide,
respectively? Student I (cold glass + blue cobalt chloride paper) and Student III (lime water + straw): answer D.

Biology / chemistry: breath carries water vapour; on a cold glass it condenses into droplets, and dry blue cobalt
chloride paper turns pink when water touches it (the water test). Blowing CO₂ through a straw into lime water
(Ca(OH)₂ solution) makes white calcium carbonate: CO₂ + Ca(OH)₂ → CaCO₃↓ + H₂O, so the water turns milky (the CO₂
test). Ice cubes are water themselves and melt, so any wetness proves nothing, and they cannot show CO₂ either.

What the animation shows:
    * hook: a head breathing out a cloud with two bubbles "H₂O ?" and "CO₂ ?", then the three set-ups I / II / III.
    * three lab benches (16:9: side by side; 9:16: benches I and III stacked), one head each.
    * bench I: breath fogs the cold glass, droplets form; the blue paper strip touches them and turns pink from the
      wet edge up; chip "blue → pink = H₂O".
    * bench II: breath on ice cubes; the ice melts by itself into a puddle; two arrows (breath? ice?) meet at the
      puddle under a big "?"; chip "no proof".
    * bench III: bubbles through the straw; the lime water turns milky with a live cloudiness readout; equation card
      CO₂ + Ca(OH)₂ → CaCO₃↓ + H₂O while white CaCO₃ grains settle; chip "clear → milky = CO₂".
    * answer D, why A / B / C fail, exam tip, recap, next: Question 10.
Colour code: water / water vapour → sky blue · carbon dioxide → orange · cobalt paper → blue, wet → pink ·
lime water → clear, CO₂-reacted → milky white · ice → pale cyan.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_H2O = "#7DD3FC"     # water / water vapour
C_CO2 = "#FB923C"     # carbon dioxide
C_COB = "#2F5FD0"     # dry cobalt chloride paper (blue)
C_PINK = "#F472B6"    # wet cobalt chloride paper (pink)
C_ICE = "#A5F3FC"     # ice
C_LIME = "#9CC9E8"    # clear lime water (drawn faint)
C_MILK = "#F1F5F9"    # milky lime water / CaCO₃
C_N2 = "#94A3B8"      # the rest of the breath
C_SKIN = "#D9A877"
FPS = 1 / 30
HL = {"water vapour": C_H2O, "carbon dioxide": C_CO2, "respectively": C_BAD}
ROMAN = {1: "I", 2: "II", 3: "III"}

_vs.SUB_COLOURS += [(r"water vapour|H₂O", C_H2O), (r"CO₂|carbon dioxide", C_CO2), (r"cobalt chloride", "#93B4FF"),
                    (r"pink", C_PINK), (r"lime water|lime solution|milky", "#E2E8F0"), (r"ice cubes", C_ICE)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def u_points(halfw, top, cy, n=20):
    """outline of a test tube: down the left side, round bottom (centre cy), up the right side."""
    pts = [np.array([-halfw, top, 0]), np.array([-halfw, cy, 0])]
    pts += [np.array([halfw * np.cos(a), cy + halfw * np.sin(a), 0]) for a in np.linspace(PI, TAU, n)]
    pts += [np.array([halfw, top, 0])]
    return pts


def paper_strip(color=C_COB, w=0.24, h=1.0, n=10):
    """the cobalt chloride paper as n stacked slices (bottom first), so it can turn pink from the wet edge up."""
    sl = VGroup(*[Rectangle(width=w, height=h / n, fill_color=color, fill_opacity=1, stroke_width=0)
                  for _ in range(n)]).arrange(UP, buff=0)
    edge = Rectangle(width=w, height=h, stroke_color=WHITE, stroke_width=2, fill_opacity=0).move_to(sl)
    g = VGroup(sl, edge)
    g.slices = sl
    return g


def tube_icon(fill, opacity, s=0.6):
    out = VMobject(stroke_color=INK, stroke_width=3).set_points_as_corners(u_points(0.28, 0.8, -0.6))
    liq = Polygon(*u_points(0.24, 0.2, -0.6), stroke_width=0, fill_color=fill, fill_opacity=opacity)
    return VGroup(liq, out).scale(s)


def head(s=1.0, at=ORIGIN):
    h = Circle(radius=0.85, fill_color=C_SKIN, fill_opacity=1, stroke_color="#8A5A35", stroke_width=4)
    hair = Arc(radius=0.88, start_angle=PI * 0.35, angle=PI * 0.9, stroke_color="#1F2937", stroke_width=16)
    eye = Dot(h.get_center() + RIGHT * 0.38 + UP * 0.22, radius=0.07, color="#1F2937")
    mouth = Circle(radius=0.11, fill_color="#7F1D1D", fill_opacity=1, stroke_width=0).move_to(
        h.get_center() + RIGHT * 0.62 + DOWN * 0.3)
    neck = Rectangle(width=0.5, height=0.45, fill_color=C_SKIN, fill_opacity=1, stroke_width=0).next_to(h, DOWN, buff=-0.1)
    body = RoundedRectangle(corner_radius=0.35, width=1.8, height=0.8, fill_color="#334155", fill_opacity=1,
                            stroke_width=0).next_to(neck, DOWN, buff=-0.05)
    g = VGroup(body, neck, h, hair, eye, mouth).scale(s)
    g.shift(np.array(at) - h.get_center())
    g.mouth, g.face = mouth, h
    return g


def glass_device():
    """cold glass (with a frost mark), its fog layer, the droplets that will form, and the blue paper at home."""
    pts = [[-0.45, 0.65, 0], [0.45, 0.65, 0], [0.36, -0.65, 0], [-0.36, -0.65, 0]]
    glass = Polygon(*pts, fill_color="#A5D8FF", fill_opacity=0.16, stroke_color="#E0F2FE", stroke_width=4)
    fog = Polygon(*pts, fill_color=WHITE, fill_opacity=0.0, stroke_width=0)
    snow = VGroup(*[Line(LEFT * 0.13, RIGHT * 0.13, stroke_width=3, color="#E0F2FE").rotate(a)
                    for a in (0, PI / 3, 2 * PI / 3)]).move_to([0.26, 0.45, 0])
    rng = np.random.default_rng(9)
    drops = VGroup()
    for _ in range(16):
        y = rng.uniform(-0.5, 0.45)
        half = 0.36 + (0.45 - 0.36) * (y + 0.65) / 1.3 - 0.1
        drops.add(Circle(radius=rng.uniform(0.035, 0.065), fill_color=C_H2O, fill_opacity=1, stroke_color=WHITE,
                         stroke_width=1).move_to([rng.uniform(-half, half), y, 0]))
    drops.set_opacity(0)
    paper = paper_strip().move_to([1.25, 0.05, 0])
    g = VGroup(glass, fog, snow, drops, paper)
    g.glass, g.fog, g.snow, g.drops, g.paper = glass, fog, snow, drops, paper
    return g


def ice_device():
    dish = Ellipse(width=1.5, height=0.32, fill_color="#475569", fill_opacity=1, stroke_color="#64748B",
                   stroke_width=2).move_to([0, -0.6, 0])
    puddle = Ellipse(width=1.1, height=0.2, fill_color=C_H2O, fill_opacity=0.85, stroke_width=0).move_to([0, -0.56, 0])
    puddle.scale(0.15)
    cubes = VGroup()
    for (x, y, a) in ((-0.3, -0.18, 0.05), (0.3, -0.16, -0.08), (0.0, 0.42, 0.2)):
        cb = RoundedRectangle(corner_radius=0.08, width=0.56, height=0.56, fill_color="#CFFAFE", fill_opacity=0.9,
                              stroke_color=WHITE, stroke_width=3).rotate(a).move_to([x, y, 0])
        shine = Line([-0.12, 0.12, 0], [0.08, 0.17, 0], stroke_width=3, color=WHITE).rotate(a).move_to(
            cb.get_center() + np.array([-0.06, 0.13, 0]))
        cubes.add(VGroup(cb, shine))
    rng = np.random.default_rng(5)
    drops = VGroup(*[Circle(radius=rng.uniform(0.035, 0.06), fill_color=C_H2O, fill_opacity=1, stroke_color=WHITE,
                            stroke_width=1).move_to(cubes[k % 3].get_center() + np.array(
                                [rng.uniform(-0.22, 0.22), rng.uniform(-0.25, 0.0), 0])) for k in range(7)])
    drops.set_opacity(0)
    g = VGroup(dish, puddle, cubes, drops)
    g.dish, g.puddle, g.cubes, g.drops = dish, puddle, cubes, drops
    return g


def tube_device():
    out = VMobject(stroke_color=INK, stroke_width=4).set_points_as_corners(u_points(0.3, 0.8, -0.62))
    liq = Polygon(*u_points(0.26, 0.22, -0.62), stroke_width=0, fill_color=C_LIME, fill_opacity=0.25)
    surf = Line([-0.26, 0.22, 0], [0.26, 0.22, 0], stroke_width=2, color=C_LIME)
    rack = Rectangle(width=1.0, height=0.12, fill_color="#475569", fill_opacity=1, stroke_width=0).move_to([0, 0.55, 0])
    g = VGroup(rack, liq, surf, out)
    g.liq, g.surf, g.out, g.rack = liq, surf, out, rack
    g.surf_y, g.bottom_y = 0.22, -0.88
    return g


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ question card with the paper's line breaks
    def _build_question(self, q, highlight, k):
        super()._build_question(q, (), k)
        W, fb = L["max_w"], round(L["body"] * k)
        paras = VGroup(*[wrap(p.strip(), W, fb, weight=BOLD) for p in q["stem"].split("\n")])
        for p in paras:
            p.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        paras.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        self.q_hl = VGroup()
        for h, col in HL.items():
            for line in paras[-1]:
                g = find_word(line, h)
                if g is None:   # wrapped over a line break: word by word
                    continue
                g.set_color(col)
                g.hl_col = col
                self.q_hl.add(g)
            if not any(getattr(g, "hl_col", None) == col for g in self.q_hl):
                for w in h.split():
                    for line in paras[-1]:
                        g = find_word(line, w)
                        if g is not None:
                            g.set_color(col)
                            g.hl_col = col
                            self.q_hl.add(g)
        # the options are short ("II and III"): a 2 × 2 grid leaves the stem room to stay large
        half = (W - 0.16) / 2
        for row in self.opts:
            box, lt, body = row[0], row[1], row[2]
            nb = RoundedRectangle(corner_radius=0.14, width=half, height=box.height, stroke_color=DIM, stroke_width=2.5,
                                  fill_color=C_CARD, fill_opacity=1).move_to(box)
            row.remove(box)
            row.submobjects.insert(0, nb)
            lt.move_to(nb.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.28 if PORTRAIT else 0.38).set_y(nb.get_y())
        self.opts.arrange_in_grid(2, 2, buff=(0.16, 0.12 if PORTRAIT else 0.16))
        card = VGroup(self.q_badge, paras, self.opts).arrange(DOWN, buff=0.3 if PORTRAIT else 0.34)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_stem, self.q_par, self.qcard = paras, paras, card
        return card

    def build_question(self, q, highlight=()):
        card = super().build_question(q, highlight)
        lim = L["sub_top"] + (0.35 if PORTRAIT else 0.15)   # keep clear of a two-line subtitle
        if card.get_bottom()[1] < lim:
            card.scale((L["top"] - lim) / card.height, about_edge=UP)
        return card

    def hl_boxes(self):
        return VGroup(*[SurroundingRectangle(g, color=getattr(g, "hl_col", C_BAD), buff=0.06, corner_radius=0.06)
                        for g in self.q_hl])

    # ------------------------------------------------------------------ breath and bubbles
    def stream(self, src, dst, cols, n=16, spread=0.35, speed=0.45, r=0.05, seed=1):
        rng = np.random.default_rng(seed)
        par = [(rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(0, TAU)) for _ in range(n)]
        dots = VGroup(*[Dot(radius=r, color=cols[i % len(cols)]) for i in range(n)])
        src, dst = np.array(src, dtype=float), np.array(dst, dtype=float)
        d = dst - src
        perp = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
        st = dict(t=0.0)

        def upd(g, dt):
            st["t"] += dt
            for dd, (ph, dy, w) in zip(g, par):
                u = (ph + speed * st["t"]) % 1.0
                dd.move_to(src + d * u + perp * (dy * spread * (0.25 + u) + 0.04 * np.sin(4 * st["t"] + w)))
                dd.set_opacity(0.95 * (1 - u ** 3))
        dots.add_updater(upd)
        upd(dots, 0)
        return dots

    def bubbles(self, tube, tip, n=9, seed=3):
        rng = np.random.default_rng(seed)
        sc = tube.out.height / 1.72
        top = tube.liq.get_top()[1] - 0.04
        par = [(rng.uniform(0, 1), rng.uniform(0.03, 0.06) * sc, rng.uniform(0, TAU)) for _ in range(n)]
        dots = VGroup(*[Circle(radius=r, fill_color=C_CO2, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1)
                        for (_, r, _) in par])
        st = dict(t=0.0)
        tip = np.array(tip, dtype=float)

        def upd(g, dt):
            st["t"] += dt
            for b, (ph, r, w) in zip(g, par):
                u = (ph + 0.9 * st["t"]) % 1.0
                b.move_to([tip[0] + 0.09 * sc * np.sin(6 * u + w), tip[1] + (top - tip[1]) * u, 0])
                b.set_opacity(0.9 if u < 0.92 else 0.2)
        dots.add_updater(upd)
        upd(dots, 0)
        return dots

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            hd = head(1.0, [L["cx"] - 2.0, 3.6, 0])
            b1p, b2p = [L["cx"] + 0.9, 4.25, 0], [L["cx"] + 1.5, 2.75, 0]
            row_y, xs = 0.15, [L["cx"] - 2.2, L["cx"], L["cx"] + 2.2]
        else:
            hd = head(1.25, [-4.6, 0.9, 0])
            b1p, b2p = [-0.9, 2.0, 0], [-0.4, -0.3, 0]
            row_y, xs = None, None
        self.play(FadeIn(hd, shift=RIGHT * 0.3), run_time=c.t(0.07))
        m = hd.mouth.get_center()
        reach = 3.2 if PORTRAIT else 4.2
        cloud = self.stream(m + RIGHT * 0.15, m + RIGHT * reach, [C_N2, C_N2, C_H2O, C_N2, C_CO2], n=24,
                            spread=0.9, speed=0.22, r=0.08, seed=4)
        self.add(cloud)
        self.wait(0.5)

        def bubble(lab, col, p):
            circ = Circle(radius=0.62, fill_color=col, fill_opacity=0.95, stroke_color=WHITE, stroke_width=4)
            t = VGroup(lat(lab, 34, weight=BOLD, color=BG), lat("?", 40, weight=BOLD, color=BG)).arrange(DOWN, buff=0.02)
            return VGroup(circ, t.move_to(circ)).move_to(p).set_z_index(3)
        b1, b2 = bubble("H₂O", C_H2O, b1p), bubble("CO₂", C_CO2, b2p)
        c.until(self.at(c, "ውሃና", early=0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, scale=0.4), run_time=0.4)
        c.until(self.at(c, "ካርቦን", early=0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(b2, scale=0.4), run_time=0.4)
        # the three set-ups, none singled out
        icons = VGroup(self.icon(1), self.icon(2), self.icon(3))
        for k, ic in enumerate(icons):
            lab = lat(ROMAN[k + 1], 30, weight=BOLD, color=C_ACCENT).next_to(ic, DOWN, buff=0.15)
            ic.add(lab)
        if PORTRAIT:
            for ic, x in zip(icons, xs):
                ic.move_to([x, row_y, 0])
        else:
            icons.arrange(DOWN, buff=0.35).scale_to_fit_height(5.4).move_to([4.9, 0.55, 0])
        q = lat("?", 70, weight=BOLD, color=C_ACC)
        if PORTRAIT:
            q.next_to(icons, DOWN, buff=0.25)
        else:
            q.next_to(icons, LEFT, buff=0.35)
        c.until(self.at(c, "እንዴት", early=0.3))
        self.play(LaggedStart(*[FadeIn(i, shift=UP * 0.2) for i in icons], lag_ratio=0.3), FadeIn(q),
                  run_time=max(FPS, min(1.2, c.left(0.6))))
        self.play(Wiggle(q), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    def icon(self, k):
        if k == 1:
            d = glass_device()
            d.drops.set_opacity(0)
            g = VGroup(d.glass, d.snow, d.paper.shift(LEFT * 0.4))
        elif k == 2:
            d = ice_device()
            g = VGroup(d.dish, d.cubes)
        else:
            d = tube_device()
            straw = Line([0.05, 1.2, 0], [0.05, -0.55, 0], stroke_width=7, color="#FDE68A")
            g = VGroup(d.liq, d.surf, straw, d.out)
        frame = RoundedRectangle(corner_radius=0.2, width=1.9, height=1.9, fill_color=C_PANEL, fill_opacity=1,
                                 stroke_color=DIM, stroke_width=2)
        g.scale_to_fit_height(1.5).move_to(frame)
        return VGroup(frame, g)

    # ------------------------------------------------------------------ question beats
    def beat_q1(self, c):
        p = self.q_par
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
        self.play(Write(p[0]), run_time=c.t(0.07))
        for i, mk in zip((1, 2, 3), ("አንደኛው", "ሁለተኛው", "ሶስተኛው")):
            c.until(self.at(c, mk, early=0.2))
            self.play(Write(p[i]), run_time=max(FPS, min(1.4, c.t(0.12))))
            box = SurroundingRectangle(p[i], color=C_ACCENT, buff=0.05, corner_radius=0.06)
            self.play(Create(box), run_time=0.3)
            self.play(FadeOut(box), run_time=0.25)
        self.wait(max(FPS, c.left(0.5)))

    def beat_q2(self, c):
        self.play(Write(self.q_par[4]), run_time=c.t(0.32))
        c.until(self.at(c, "በቅደም", early=0.3))
        boxes = self.hl_boxes()
        if len(boxes):
            self.sfx("pop", -12)
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.5))))
            self.play(FadeOut(boxes), run_time=max(FPS, min(0.25, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))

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
        self.wait(max(FPS, c.left(0.5)))

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        o = self.opts
        c.until(self.at(c, "በረዶ ላይም", early=0.2))
        cube = RoundedRectangle(corner_radius=0.05, width=0.32, height=0.32, fill_color="#CFFAFE", fill_opacity=0.9,
                                stroke_color=WHITE, stroke_width=2)
        drop = Circle(radius=0.06, fill_color=C_H2O, fill_opacity=1, stroke_width=0).next_to(cube, DOWN, buff=0.03)
        chip = self.row_chip(0, [VGroup(cube, drop), lat("II", 26, weight=BOLD, color=C_ICE),
                                 mtx(r"\Rightarrow", INK, 34), lat("water vapour ?", 26, weight=BOLD, color=C_H2O)],
                             color=C_ACC)
        self.play(*[o[j].animate.set_opacity(0.4) for j in (1, 2, 3)], o[0][0].animate.set_stroke(C_ACC, width=5),
                  run_time=0.4)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን ያ ውሃ", early=0.2))
        self.play(Wiggle(o[0][1]), Indicate(chip[1][-1], color=WHITE, scale_factor=1),
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        c.until(self.at(c, "ወይስ", early=0.2))
        self.play(Wiggle(chip[1][0]), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ the three lab benches
    def geo(self):
        if PORTRAIT:
            return {1: dict(c=[L["cx"], 3.2, 0], w=6.4, h=3.3), 3: dict(c=[L["cx"], -0.6, 0], w=6.4, h=3.3)}
        return {k: dict(c=[x, 0.45, 0], w=4.15, h=5.35) for k, x in ((1, -4.4), (2, 0.0), (3, 4.4))}

    def apparatus(self, k):
        hd = head(0.5, [-1.35, 0.35, 0])
        if k == 1:
            dev = glass_device().shift(RIGHT * 0.3 + DOWN * 0.05)
            app = VGroup(hd, dev)
        elif k == 2:
            dev = ice_device().shift(RIGHT * 0.55)
            app = VGroup(hd, dev)
        else:
            dev = tube_device().shift(RIGHT * 0.95 + DOWN * 0.05)
            m = hd.mouth.get_center()
            straw = VMobject(stroke_color="#FDE68A", stroke_width=7).set_points_as_corners(
                [m + RIGHT * 0.04, [0.3, 1.18, 0], [0.95, 1.18, 0], [0.95, -0.62, 0]])
            dev.straw = straw
            app = VGroup(hd, straw, dev)
        app.hd, app.dev = hd, dev
        return app

    def panel(self, k, title, desc):
        g = self.geo()[k]
        cx, cy = g["c"][0], g["c"][1]
        frame = RoundedRectangle(corner_radius=0.2, width=g["w"], height=g["h"], fill_color=C_PANEL, fill_opacity=1,
                                 stroke_color=DIM, stroke_width=2).move_to(g["c"])
        t = lat(f"Student {ROMAN[k]}", 30 if not PORTRAIT else 28, weight=BOLD, color=C_ACCENT)
        d = lat(desc, 22 if not PORTRAIT else 19, color=DIM)
        app = self.apparatus(k)
        if PORTRAIT:
            t.move_to(frame.get_corner(UL) + np.array([0.2 + t.width / 2, -0.3, 0]))
            d.next_to(t, RIGHT, buff=0.25)
            if d.get_right()[0] > frame.get_right()[0] - 0.15:
                d.scale_to_fit_width(frame.get_right()[0] - 0.15 - d.get_left()[0]).next_to(t, RIGHT, buff=0.25)
            app.scale(0.92).move_to([cx - 1.3, cy - 0.25, 0])
            slot = np.array([cx + 1.9, cy - 0.55, 0])
            rslot = np.array([cx + 1.9, cy + 0.45, 0])
        else:
            t.move_to([cx, cy + g["h"] / 2 - 0.35, 0])
            app.scale(1.1).move_to([cx, cy + 0.6, 0])
            d.move_to([cx, cy - 0.95, 0])
            fit(d, g["w"] - 0.3)
            slot = np.array([cx, cy - g["h"] / 2 + 0.72, 0])
            rslot = np.array([cx, cy - 1.42, 0])
        dim = RoundedRectangle(corner_radius=0.2, width=g["w"], height=g["h"], fill_color=BG, fill_opacity=0.62,
                               stroke_width=0).move_to(g["c"]).set_z_index(8)
        P = VGroup(frame, t, d, app)
        P.frame, P.app, P.shade, P.slot, P.rslot, P.w = frame, app, dim, slot, rslot, g["w"]
        return P

    def build_benches(self, c, ks, rt):
        names = {1: "cold glass + blue cobalt chloride paper", 2: "ice cubes", 3: "lime water + straw"}
        self.P = {k: self.panel(k, f"Student {ROMAN[k]}", names[k]) for k in ks}
        self.play(*[FadeIn(self.P[k], shift=UP * 0.15) for k in ks], run_time=rt)

    def focus(self, k, rt=0.4):
        """dim every bench but k."""
        anims = []
        for j, P in self.P.items():
            on = P.shade in self.mobjects
            if j == k and on:
                anims.append(FadeOut(P.shade))
            elif j != k and not on:
                anims.append(FadeIn(P.shade))
        if anims:
            self.play(*anims, run_time=rt)
        for j, P in self.P.items():
            if j == k and P.shade in self.mobjects:
                self.remove(P.shade)

    def chip(self, k, parts, color):
        P = self.P[k]
        g = VGroup(*parts).arrange(RIGHT, buff=0.16)
        box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.35, height=g.height + 0.25, stroke_color=color,
                               stroke_width=3, fill_color=BG, fill_opacity=0.95)
        ch = VGroup(box, g.move_to(box))
        maxw = (2.45 if PORTRAIT else P.w - 0.3)
        if ch.width > maxw:
            ch.scale_to_fit_width(maxw)
        return ch.move_to(P.slot).set_z_index(9)

    def beat_cold(self, c):
        self.build_benches(c, (1, 2, 3), c.t(0.08))
        self.play(FadeIn(self.P[2].shade), FadeIn(self.P[3].shade), run_time=0.3)
        A = self.P[1].app
        g = A.dev
        m = A.hd.mouth.get_center()
        c.until(self.at(c, "ስንተነፍስ", early=0.4))
        self.sfx("whoosh", -14)
        self.br = self.stream(m + RIGHT * 0.05, g.glass.get_left() + RIGHT * 0.25, [C_H2O, C_N2, C_H2O], n=14,
                              spread=0.22, speed=0.55, r=0.045, seed=2)
        self.add(self.br)
        c.until(self.at(c, "የውሃ ትነት", early=0.3))
        lab = lat("H₂O", 24, weight=BOLD, color=C_H2O).next_to(A.hd.face, UP, buff=0.08).shift(RIGHT * 0.55)
        self.play(FadeIn(lab, shift=UP * 0.1), Circumscribe(g.glass, color=C_H2O), run_time=0.7)
        c.until(self.at(c, "ቀዝቅዞ", early=0.3))
        self.sfx("sparkle", -14)
        self.play(g.fog.animate.set_fill(opacity=0.32),
                  LaggedStart(*[d.animate.set_opacity(1) for d in g.drops], lag_ratio=0.12),
                  run_time=max(FPS, min(2.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.h2o_lab = lab

    def beat_cobalt(self, c, tt=False):
        if tt:
            self.build_benches(c, (1, 3), c.t(0.06))
            self.play(FadeIn(self.P[3].shade), run_time=0.25)
            A = self.P[1].app
            m = A.hd.mouth.get_center()
            self.br = self.stream(m + RIGHT * 0.05, A.dev.glass.get_left() + RIGHT * 0.25, [C_H2O, C_N2, C_H2O],
                                  n=14, spread=0.22, speed=0.55, r=0.045, seed=2)
            self.add(self.br)
            self.play(A.dev.fog.animate.set_fill(opacity=0.32), A.dev.drops.animate.set_opacity(1), run_time=c.t(0.1))
        A = self.P[1].app
        g = A.dev
        lab = VGroup(lat("cobalt", 18, weight=BOLD, color="#93B4FF"), lat("chloride", 18, weight=BOLD, color="#93B4FF")
                     ).arrange(DOWN, buff=0.03).next_to(g.paper, UP, buff=0.08)
        if lab.get_right()[0] > self.P[1].frame.get_right()[0] - 0.1:
            lab.shift(LEFT * (lab.get_right()[0] - self.P[1].frame.get_right()[0] + 0.1))
        self.play(FadeIn(lab, shift=UP * 0.1), Indicate(g.paper, color=WHITE, scale_factor=1), run_time=0.6)
        c.until(self.at(c, "ውሃ ሲነካው", early=0.4))
        self.drop(self.br, getattr(self, "h2o_lab", None), rt=0.25)
        home = g.paper.get_center()
        self.play(g.paper.animate.move_to(g.glass.get_center() + DOWN * 0.05), lab.animate.set_opacity(0), run_time=0.6)
        c.until(self.at(c, "ወደ ሮዝ", early=0.5))
        self.sfx("sparkle", -12)
        self.play(LaggedStart(*[s.animate.set_fill(C_PINK) for s in g.paper.slices], lag_ratio=0.18),
                  run_time=max(FPS, min(1.4, c.left(0.4))))
        self.play(g.paper.animate.move_to(home), lab.animate.set_opacity(1), run_time=max(FPS, min(0.5, c.left(0.4))))
        c.until(self.at(c, "ይህ የውሃ", early=0.3))
        ch = self.chip(1, [paper_strip(C_COB, 0.16, 0.5, 1), mtx(r"\rightarrow", INK, 32), paper_strip(C_PINK, 0.16, 0.5, 1),
                           mtx("=", INK, 32), lat("H₂O", 28, weight=BOLD, color=C_H2O)], C_H2O)
        self.sfx("ding", -12)
        self.play(FadeIn(ch, shift=UP * 0.15), run_time=max(FPS, min(0.5, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))

    def beat_ice(self, c):
        self.focus(2, rt=0.35)
        A = self.P[2].app
        g = A.dev
        m = A.hd.mouth.get_center()
        self.br = self.stream(m + RIGHT * 0.05, g.cubes.get_left() + RIGHT * 0.1, [C_H2O, C_N2, C_H2O], n=14,
                              spread=0.22, speed=0.55, r=0.045, seed=6)
        self.add(self.br)
        c.until(self.at(c, "ይቀልጣልም", early=0.4))
        self.play(*[cb.animate.scale(0.82).shift(DOWN * 0.04) for cb in g.cubes],
                  g.puddle.animate.scale(1 / 0.15), g.drops.animate.set_opacity(1),
                  run_time=max(FPS, min(1.6, c.left(0.4))))
        c.until(self.at(c, "ስለዚህ", early=0.3))
        p = g.puddle.get_center()
        a1 = Arrow(m + RIGHT * 0.15 + DOWN * 0.15, p + LEFT * 0.35 + UP * 0.1, buff=0.05, color=C_N2, stroke_width=4,
                   max_tip_length_to_length_ratio=0.2)
        a2 = Arrow(g.cubes[2].get_top() + UP * 0.3 + RIGHT * 0.45, p + RIGHT * 0.3 + UP * 0.12, buff=0.05, color=C_ICE,
                   stroke_width=4, max_tip_length_to_length_ratio=0.2)
        q = lat("?", 64, weight=BOLD, color=C_ACC).next_to(g.cubes, UP, buff=0.1).set_z_index(4)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(q, scale=0.5), run_time=0.7)
        self.play(Wiggle(q), run_time=max(FPS, min(0.8, c.left(0.4))))
        c.until(self.at(c, "አያረጋግጥም", early=0.4))
        ch = self.chip(2, [x_mark(r=0.16), am("ማረጋገጫ የለም", 24, weight=BOLD)], C_BAD)
        self.sfx("wrong", -16)
        self.play(FadeIn(ch, shift=UP * 0.15), run_time=max(FPS, min(0.45, c.left(0.5))))
        self.wait(max(FPS, c.left(0.6)))
        self.drop(self.br, rt=max(FPS, min(0.2, c.left(0.6))))

    def beat_lime(self, c, tt=False):
        self.focus(3, rt=0.35)
        P = self.P[3]
        A = P.app
        g = A.dev
        self.cloud_tr = ValueTracker(0)
        ro = self.readout("", self.cloud_tr, "%", decimals=0, color=C_MILK, size=26 if not PORTRAIT else 24)
        rl = am("ድፍርስነት", 20, color=DIM)
        rg = VGroup(rl, ro).arrange(RIGHT, buff=0.12).move_to(P.rslot)
        self.frozen(ro, FadeIn(rg), run_time=0.3)
        c.until(self.at(c, "በስትሮው", early=0.4))
        self.play(ShowPassingFlash(g.straw.copy().set_stroke(C_ACC, width=9), time_width=0.6), run_time=0.6)
        tip = g.straw.get_end() + UP * 0.03
        self.bub = self.bubbles(g, tip)
        self.add(self.bub)
        self.sfx("whoosh", -16)
        lab = lat("CO₂", 24, weight=BOLD, color=C_CO2).next_to(g.out, LEFT, buff=0.12).shift(DOWN * 0.35)
        self.play(FadeIn(lab, shift=RIGHT * 0.1), run_time=0.4)
        c.until(self.at(c, "ውሃው እንደ", early=0.4))
        self.play(g.liq.animate.set_fill(C_MILK, opacity=0.92), g.surf.animate.set_color(C_MILK),
                  self.cloud_tr.animate.set_value(100), run_time=max(FPS, min(2.2, c.left(0.75))))
        if tt:
            ch = self.chip(3, [tube_icon(C_LIME, 0.25, 0.32), mtx(r"\rightarrow", INK, 32), tube_icon(C_MILK, 0.92, 0.32),
                               mtx("=", INK, 32), lat("CO₂", 28, weight=BOLD, color=C_CO2)], C_CO2)
            self.sfx("ding", -12)
            self.play(FadeIn(ch, shift=UP * 0.15), run_time=max(FPS, min(0.45, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.co2_lab = lab

    def beat_caco3(self, c):
        g = self.P[3].app.dev
        parts = [r"\mathrm{CO_2}", "+", r"\mathrm{Ca(OH)_2}", r"\rightarrow", r"\mathrm{CaCO_3}\!\downarrow", "+",
                 r"\mathrm{H_2O}"]
        eq = MathTex(*parts, font_size=46, color=INK)
        for i, col in ((0, C_CO2), (2, "#D9F99D"), (4, C_MILK), (6, C_H2O)):
            eq[i].set_color(col)
        n1 = am("ኖራ (lime water)", 22, color="#D9F99D").next_to(eq[2], DOWN, buff=0.22)
        n2 = am("ነጭ ዝቃጭ", 24, weight=BOLD, color=C_MILK).next_to(eq[4], DOWN, buff=0.22)
        body = VGroup(eq, n1, n2)
        box = SurroundingRectangle(body, buff=0.35, corner_radius=0.2, color=C_CO2, stroke_width=3, fill_color=C_CARD,
                                   fill_opacity=1)
        card = VGroup(box, body).move_to([-2.2, 0.75, 0]).set_z_index(10)
        for m in card.get_family():
            m.set_z_index(10)
        self.sfx("pop", -12)
        self.play(FadeIn(box, scale=0.94), Write(eq), run_time=c.t(0.16))
        self.play(FadeIn(n1), Indicate(eq[0], color=C_CO2, scale_factor=1), run_time=0.5)
        c.until(self.at(c, "ነጭ ካልሲየም", early=0.4))
        rng = np.random.default_rng(8)
        sc = g.out.height / 1.72
        cxp = g.out.get_center()[0]
        bot = g.liq.get_bottom()[1]
        grains = VGroup(*[Dot(radius=0.035 * sc, color=WHITE).move_to(
            [cxp + rng.uniform(-0.18, 0.18) * sc, bot + rng.uniform(0.25, 1.0) * sc, 0]) for _ in range(18)])
        targets = [[cxp + rng.uniform(-0.16, 0.16) * sc, bot + rng.uniform(0.04, 0.12) * sc, 0] for _ in range(18)]
        self.play(FadeIn(grains), FadeIn(n2, shift=UP * 0.1), Circumscribe(eq[4], color=C_MILK), run_time=0.7)
        self.play(*[d.animate.move_to(t) for d, t in zip(grains, targets)], run_time=max(FPS, min(1.4, c.left(0.4))))
        c.until(self.at(c, "ይህ የሱ", early=0.3))
        ch = self.chip(3, [tube_icon(C_LIME, 0.25, 0.32), mtx(r"\rightarrow", INK, 32), tube_icon(C_MILK, 0.92, 0.32),
                           mtx("=", INK, 32), lat("CO₂", 28, weight=BOLD, color=C_CO2)], C_CO2)
        self.sfx("ding", -12)
        self.play(FadeIn(ch, shift=UP * 0.15), run_time=max(FPS, min(0.45, c.left(0.5))))
        self.wait(max(FPS, c.left(0.6)))

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = o[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        sz = 24 if not PORTRAIT else 22

        def ice_ne(what, col):
            return [lat("II", sz + 2, weight=BOLD, color=C_ICE), am("(በረዶ)", sz - 2, color=C_ICE), mtx(r"\neq", INK, 32),
                    lat(what, sz, weight=BOLD, color=col)]
        ca = self.row_chip(0, ice_ne("water test", C_H2O), color=C_BAD)
        cb = self.row_chip(1, ice_ne("CO₂ test", C_CO2), color=C_BAD)
        cc = self.row_chip(2, ice_ne("water test", C_H2O) + [lat("·", sz, color=DIM), lat("I", sz + 2, weight=BOLD,
                           color=C_ACCENT), mtx(r"\neq", INK, 32), lat("CO₂ test", sz, weight=BOLD, color=C_CO2)],
                           color=C_BAD)
        c.until(self.at(c, "ኤ፣", early=0.2))
        self.sfx("pop", -14)
        self.play(o[0].animate.set_opacity(1), FadeIn(ca, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ቢ እና", early=0.2))
        for i, ch in ((1, cb), (2, cc)):
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_rows(self, with_resp=True):
        r1 = VGroup(lat("H₂O", 36, weight=BOLD, color=C_H2O), lat(":", 34), paper_strip(C_COB, 0.2, 0.62, 1),
                    mtx(r"\rightarrow", INK, 40), paper_strip(C_PINK, 0.2, 0.62, 1),
                    lat("cobalt chloride", 28, color=DIM)).arrange(RIGHT, buff=0.22)
        r2 = VGroup(lat("CO₂", 36, weight=BOLD, color=C_CO2), lat(":", 34), tube_icon(C_LIME, 0.25, 0.42),
                    mtx(r"\rightarrow", INK, 40), tube_icon(C_MILK, 0.92, 0.42),
                    lat("lime water", 28, color=DIM)).arrange(RIGHT, buff=0.22)
        rows = [r1, r2]
        if with_resp:
            rows.append(VGroup(lat("respectively", 32, weight=BOLD, color=C_BAD), mtx("=", INK, 40),
                               am("በቅደም ተከተል", 32, weight=BOLD)).arrange(RIGHT, buff=0.22))
        return rows

    def beat_tip(self, c, head, rows, marks):
        g = self.card(head, rows)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.14))
        for b, mk in zip(content[1:], marks):
            c.until(self.at(c, mk, early=0.3))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=max(FPS, min(0.6, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}
RECAP = ["I · cobalt chloride → pink (H₂O)", "III · lime water → milky (CO₂)", "መልሱ D"]


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("cold") as c:
            self.clear(c.t(0.05))
            self.beat_cold(c)
        with self.cue("cobalt") as c:
            self.beat_cobalt(c)
        with self.cue("ice") as c:
            self.beat_ice(c)
        with self.cue("lime") as c:
            self.beat_lime(c)
        with self.cue("caco3") as c:
            self.beat_caco3(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, "የፈተና ምክር", self.tip_rows(), ("ውሃ፣", "ካርቦን", "ውሃን"))
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "red blood cells · minerals")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.34))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.05))
            boxes = self.hl_boxes()
            if len(boxes):
                self.play(Create(boxes), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("cobalt") as c:
            self.clear(c.t(0.05))
            self.beat_cobalt(c, tt=True)
        with self.cue("lime") as c:
            self.beat_lime(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, "አስታውሱ", self.tip_rows(with_resp=False), ("ኮባልት", "የኖራ"))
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
