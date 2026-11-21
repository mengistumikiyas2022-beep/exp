"""2017 E.C. Biology · Question 4 — a potato slice in hypertonic (group I) and hypotonic (group II) solution:
group I becomes FLACCID, group II becomes TURGID (answer C).

What the animation shows:
    * hook: a potato slice drops into a beaker of salty water; two possible endings pop up — a firm strip
      ("turgid?") and a limp strip ("flaccid?") — the answer is not shown.
    * the trap: "hyper" sounds like "more", so the cell must swell (option A) — but what is "more" is the SOLUTE.
    * two beakers: hypertonic (many yellow solute dots) and hypotonic (almost none), blue water dots in both.
    * zoom: a labelled plant cell (cell wall, membrane, big vacuole with its cell-sap solutes), then the osmosis
      rule on a membrane: water dots cross towards the side with more solute.
    * the lab: two solution panels, each holding a row of potato cells (live, drawn from a state tracker), and under
      each a clamped potato strip with live readouts (% water in the cells, strip length).
        group I (hypertonic): water dots stream OUT, vacuoles shrink, the membrane pulls off the wall
        (plasmolysis), the strip droops and shortens → FLACCID stamp.
        group II (hypotonic): water streams IN, vacuoles swell, pressure arrows push on the walls, the wall holds,
        the strip straightens and lengthens → TURGID stamp.
    * red blood cell (no wall) in the same hypotonic water swells and BURSTS (haemolysis) while the walled plant
      cell beside it only becomes turgid — why option B's word belongs to animal cells.
    * memory hook: HYPER-tonic → water leaves (the cell gets thin) · HYPO-tonic → water enters (the cell gets big,
      like a hippo), recap.
Demo numbers (chosen for the picture, not from the question): potato ≈ 80 % water; strip 5.0 cm → 4.6 cm
(hypertonic) / 5.3 cm (hypotonic).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from osmo import (C_HPO, C_HYP, C_MEM, C_RBC, C_SOL, C_VAC, C_WALL, C_WAT, POT, TINT_HPO, TINT_HYP,  # noqa: E402
                  beaker, clamp, hippo, plant_cell, rbc, scatter, slice_side, strip, water_mol)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [
    (r"hypertonic|HYPER(-tonic)?|FLACCID|flaccid|plasmolysis", C_HYP),
    (r"hypotonic|HYPO(-tonic)?|TURGID|turgid", C_HPO),
    (r"haemolysis|haemolyzed|red blood cell", C_RBC),
    (r"cell wall", C_WALL),
    (r"solute", C_SOL),
    (r"[Oo]smosis|vacuole", C_WAT),
]


def ticker(speed):
    tr = ValueTracker(0.0)
    tr.add_updater(lambda m, dt: m.increment_value(speed * dt))
    return tr


def stamp(text, col, size=34):
    t = lat(text, size, color=col, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.4, height=t.height + 0.26, stroke_color=col,
                           stroke_width=4, fill_color=BG, fill_opacity=0.9)
    return VGroup(box, t.move_to(box)).rotate(6 * DEGREES).set_z_index(25)


def outcome_card(word, am_word, col, beta, w=3.0):
    """a clamped potato strip (firm or limp) with its name: one possible ending (the hook)."""
    s = VGroup(clamp(0, 0, 0.8), strip(0, 0, 1.9, beta, 0.8))
    txt = VGroup(lat(word, 34, color=col, weight=BOLD), am(am_word, 26, color=col)).arrange(DOWN, buff=0.08)
    inner = VGroup(s, txt).arrange(RIGHT, buff=0.35)
    box = RoundedRectangle(corner_radius=0.18, width=max(w, inner.width + 0.5), height=max(1.6, inner.height + 0.4),
                           stroke_color=col, stroke_width=3, fill_color=C_PANEL, fill_opacity=1)
    return VGroup(box, inner.move_to(box))


class Side:
    """one solution panel of the lab: trackers + mobjects."""
    pass


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: salty water — firm or limp?
    def beat_hook(self, c):
        if PORTRAIT:
            bx, by, bw, bh, ty = L["cx"], 2.0, 3.4, 2.9, 4.85
        else:
            bx, by, bw, bh, ty = -3.3, -0.45, 3.6, 3.1, 3.25
        title = am("ድንቹ ምን ይሆናል?", 48, weight=BOLD).move_to([L["cx"] if PORTRAIT else 0, ty, 0])
        b = beaker(bw, bh, TINT_HYP).move_to([bx, by, 0])
        lab = am("ጨዋማ ውሃ", 32, color=C_HYP, weight=BOLD).next_to(b, DOWN, buff=0.2)
        liq = b.liq
        salt = scatter(liq.get_center(), liq.width, liq.height, 22, C_SOL, 0.055, 11)
        sl = slice_side(1.5, 0.32).move_to([bx, by + bh / 2 + 1.0, 0])
        if PORTRAIT:
            ct = outcome_card("turgid?", "ይጠነክራል", C_HPO, 0.0, 3.0).move_to([L["cx"] - 1.6, -1.15, 0])
            cf = outcome_card("flaccid?", "ይልፈሰፈሳል", C_HYP, 1.15, 3.0).move_to([L["cx"] + 1.6, -1.15, 0])
            VGroup(ct, cf).scale_to_fit_width(6.3).move_to([L["cx"], -1.2, 0])
            orr = am("ወይስ", 30, color=DIM).move_to([L["cx"], -0.15, 0])
        else:
            ct = outcome_card("turgid?", "ይጠነክራል", C_HPO, 0.0, 4.3).move_to([3.3, 1.05, 0])
            cf = outcome_card("flaccid?", "ይልፈሰፈሳል", C_HYP, 1.15, 4.3).move_to([3.3, -1.55, 0])
            orr = am("ወይስ", 30, color=DIM).move_to([3.3, -0.25, 0])
        q = lat("?", 120 if not PORTRAIT else 96, color=C_ACC, weight=BOLD).move_to(b.get_corner(UR) + LEFT * 0.4 + DOWN * 0.7)
        self.sfx("whoosh", -12)
        self.play(FadeIn(b, shift=UP * 0.2), FadeIn(lab), FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 1.2) for d in salt], lag_ratio=0.04), run_time=0.8)
        c.until(self.at(c, "በጨዋማ"))
        self.add(sl)
        self.play(sl.animate.move_to(liq.get_center() + UP * 0.2).rotate(-0.15), run_time=0.45, rate_func=rush_into)
        drops = VGroup(*[Dot(liq.get_top() + RIGHT * x, radius=0.05, color=C_WAT) for x in (-0.5, -0.2, 0.25, 0.55)])
        self.sfx("pop", -10)
        self.play(*[d.animate.shift(UP * 0.5 + RIGHT * 0.3 * np.sign(d.get_x() - bx)).set_opacity(0) for d in drops],
                  FadeIn(q, scale=0.4), run_time=0.4)
        self.remove(drops)
        c.until(self.at(c, "ይጠነክራል"))
        self.sfx("pop", -10)
        self.play(FadeIn(ct, shift=LEFT * 0.3), run_time=0.4)
        c.until(self.at(c, "ይልፈሰፈሳል"))
        self.sfx("pop", -10)
        self.play(FadeIn(orr), FadeIn(cf, shift=LEFT * 0.3), run_time=0.4)
        self.play(Wiggle(q, scale_value=1.3), Indicate(ct, color=C_HPO, scale_factor=1.05),
                  Indicate(cf, color=C_HYP, scale_factor=1.05), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ question card
    def color_stem(self):
        self.w_hyper, self.w_hypo = VGroup(), VGroup()
        for line in self.q_stem:
            g = find_word(line, "hypertonic")
            if g is not None:
                g.set_color(C_HYP)
                self.w_hyper.add(g)
            g = find_word(line, "hypotonic")
            if g is not None:
                g.set_color(C_HPO)
                self.w_hypo.add(g)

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
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_BAD, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (1, 2, 3)],
                  run_time=c.t(0.08))
        c.until(self.at(c, "ሃይፐር ማለት"))
        s = 22 if PORTRAIT else 26
        chip = self.row_chip(0, [lat("hyper = ብዙ", s, color=C_HYP, weight=BOLD), am("→ ያብጣል?", s, color=INK)],
                             color=C_BAD, cover=0.6)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), Indicate(self.w_hyper, color=C_HYP, scale_factor=1.2), run_time=0.6)
        c.until(self.at(c, "ግን"))
        und = Underline(self.w_hyper, color=C_HYP, stroke_width=5, buff=0.04)
        dots = VGroup(*[Dot(radius=0.06, color=C_SOL) for _ in range(5)]).arrange_in_grid(2, 3, buff=0.06)
        chip2 = self.row_chip(0, [dots, am("ብዙ የሆነው solute (ጨው) ነው!", s, color=C_SOL, weight=BOLD)], color=C_SOL,
                              cover=0.6)
        self.sfx("pop", -10)
        self.play(Create(und), Transform(chip, chip2), run_time=0.6)
        self.play(Indicate(chip, color=C_SOL, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ two beakers (YouTube)
    def beat_beakers(self, c):
        X, y, bw, bh = 3.45, -0.55, 3.6, 3.0
        B, parts = [], []
        for k, (x, tint, name, col) in enumerate(((-X, TINT_HYP, "hypertonic", C_HYP), (X, TINT_HPO, "hypotonic", C_HPO))):
            b = beaker(bw, bh, tint).move_to([x, y, 0])
            liq = b.liq
            wat = scatter(liq.get_center(), liq.width, liq.height, 16, C_WAT, 0.04, 20 + k)
            sol = scatter(liq.get_center(), liq.width, liq.height, 26 if k == 0 else 3, C_SOL, 0.06, 30 + k)
            ttl = VGroup(am("ቡድን " + ("I" if k == 0 else "II"), 34, weight=BOLD), lat(name, 34, color=col, weight=BOLD)
                         ).arrange(RIGHT, buff=0.25).next_to(b, UP, buff=0.3)
            sl = slice_side(1.5, 0.32).move_to(liq.get_center() + UP * 0.15 + RIGHT * 0.2)
            B.append(b)
            parts.append((b, wat, sol, ttl, sl))
        legend = VGroup(VGroup(Dot(radius=0.08, color=C_SOL), lat("solute (ጨው)", 26, color=C_SOL)).arrange(RIGHT, buff=0.15),
                        VGroup(water_mol(1.3), lat("water (ውሃ)", 26, color=C_WAT)).arrange(RIGHT, buff=0.15)
                        ).arrange(RIGHT, buff=0.8).move_to([0, 3.3, 0])
        self.sfx("whoosh", -12)
        self.play(*[FadeIn(p[0], shift=UP * 0.2) for p in parts], *[FadeIn(p[1]) for p in parts], FadeIn(legend),
                  run_time=c.t(0.1))
        self.play(*[FadeIn(p[4], shift=DOWN * 1.2) for p in parts], run_time=0.4)
        self.play(FadeIn(parts[0][3], shift=DOWN * 0.2), run_time=0.35)
        c.until(self.at(c, "ብዙ ጨው"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in parts[0][2]], lag_ratio=0.05), run_time=0.9)
        ch1 = VGroup(lat("solute", 28, color=C_SOL), am("ብዙ", 30, color=C_SOL, weight=BOLD), lat("↑", 30, color=C_SOL)
                     ).arrange(RIGHT, buff=0.15).next_to(B[0], DOWN, buff=0.2)
        self.play(FadeIn(ch1, shift=UP * 0.1), run_time=0.3)
        c.until(self.at(c, "በቀኝ"))
        self.play(FadeIn(parts[1][3], shift=DOWN * 0.2), run_time=0.35)
        c.until(self.at(c, "ጨው በጣም"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in parts[1][2]], lag_ratio=0.2), run_time=0.5)
        ch2 = VGroup(lat("solute", 28, color=C_SOL), am("ትንሽ", 30, color=C_SOL, weight=BOLD), lat("↓", 30, color=C_SOL)
                     ).arrange(RIGHT, buff=0.15).next_to(B[1], DOWN, buff=0.2)
        self.play(FadeIn(ch2, shift=UP * 0.1), run_time=max(0.2, min(0.4, c.left(0.4))))
        self.play(Indicate(parts[0][2], color=C_SOL, scale_factor=1.1), run_time=max(0.2, min(0.8, c.left(0.6))))
        self.beaker_slices = (parts[0][4], parts[1][4])
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ zoom + osmosis rule (YouTube)
    def beat_zoom(self, c):
        sl = self.beaker_slices[0]
        mag = VGroup(Circle(radius=0.95, stroke_color=C_ACC, stroke_width=6),
                     Line(ORIGIN, DR * 0.6, stroke_color=C_ACC, stroke_width=10).shift(DR * 0.72)).move_to(sl.get_center() + DR * 0.12)
        self.play(Create(mag), run_time=0.45)
        self.clear(0.3)
        pc = plant_cell([-3.6, 0.25, 0], 3.8, 3.0, 0.0, k=2.0)
        rx = 0.2
        targets = [(pc.wall.get_right() + UP * 0.9, "cell wall", C_WALL),
                   (pc.mem.get_right() + DOWN * 0.2, "cell membrane", C_MEM),
                   (pc.vac.get_corner(UR) + DL * 0.25, "vacuole (cell sap)", C_VAC),
                   (pc[3][0].get_center(), "solute", C_SOL)]
        labels = VGroup()
        for k, (p, txt, col) in enumerate(targets):
            t = lat(txt, 30, color=col, weight=BOLD).move_to([rx, 1.55 - 0.75 * k, 0], aligned_edge=LEFT)
            ln = Line(t.get_left() + LEFT * 0.1, p, stroke_color=col, stroke_width=2.5)
            labels.add(VGroup(ln, t, Dot(p, radius=0.05, color=col)))
        self.sfx("whoosh", -12)
        self.play(GrowFromCenter(pc), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(l, shift=LEFT * 0.2) for l in labels], lag_ratio=0.3), run_time=1.1)
        c.until(self.at(c, "ውሃ ሁሌም"))
        # the osmosis rule on a membrane
        cx, cy, w, h = 1.9, 0.3, 7.2, 2.9
        box = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=DIM, stroke_width=3,
                               fill_color="#101826", fill_opacity=1).move_to([cx, cy, 0])
        memb = DashedLine([cx, cy - h / 2, 0], [cx, cy + h / 2, 0], dash_length=0.12, stroke_color=C_MEM, stroke_width=5)
        lw = scatter([cx - w / 4, cy, 0], w / 2 - 0.3, h - 0.3, 9, C_WAT, 0.045, 41)
        rw = scatter([cx + w / 4, cy, 0], w / 2 - 0.3, h - 0.3, 9, C_WAT, 0.045, 42)
        ls = scatter([cx - w / 4, cy, 0], w / 2 - 0.3, h - 0.3, 3, C_SOL, 0.07, 43)
        rs = scatter([cx + w / 4, cy, 0], w / 2 - 0.3, h - 0.3, 15, C_SOL, 0.07, 44)
        tr = ticker(0.45)
        lanes = [cy - 0.9, cy - 0.3, cy + 0.3, cy + 0.9]

        def flow():
            g = VGroup()
            for i, yy in enumerate(lanes):
                u = (tr.get_value() + i * 0.29) % 1.0
                x = cx - 1.6 + 3.2 * u
                g.add(Dot([x, yy + 0.08 * np.sin(6 * u + i), 0], radius=0.06, color=C_WAT).set_opacity(np.sin(PI * u)))
            return g.set_z_index(5)
        fl = always_redraw(flow)
        arr = Arrow([cx - 1.4, cy + h / 2 + 0.35, 0], [cx + 1.4, cy + h / 2 + 0.35, 0], buff=0, color=C_WAT, stroke_width=7)
        h2o = VGroup(water_mol(1.4), lat("H₂O", 28, color=C_WAT, weight=BOLD)).arrange(RIGHT, buff=0.12).next_to(arr, LEFT, buff=0.15)
        lab_l = am("ትንሽ solute", 28, color=C_SOL).move_to([cx - w / 4, cy - h / 2 - 0.35, 0])
        lab_r = am("ብዙ solute", 30, color=C_SOL, weight=BOLD).move_to([cx + w / 4, cy - h / 2 - 0.35, 0])
        mlab = lat("membrane", 22, color=C_MEM).next_to(memb, DOWN, buff=0.12)
        self.play(pc.animate.scale(0.45).move_to([-5.45, 0.3, 0]), FadeOut(labels), run_time=0.6)
        self.remove(labels)
        self.play(FadeIn(box), Create(memb), FadeIn(lw), FadeIn(rw), FadeIn(mlab), run_time=0.5)
        self.play(FadeIn(ls, scale=0.5), FadeIn(rs, scale=0.5), FadeIn(lab_l), FadeIn(lab_r), run_time=0.5)
        self.add(tr, fl)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arr), FadeIn(h2o), run_time=0.5)
        c.until(self.at(c, "ኦስሞሲስ"))
        osm = lat("OSMOSIS", 46, color=C_WAT, weight=BOLD).move_to([cx, -2.3, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(osm, scale=0.5), Indicate(rs, color=C_SOL, scale_factor=1.15), run_time=0.5)
        self.play(Circumscribe(lab_r, color=C_SOL), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the lab: two panels of potato cells
    def build_lab(self):
        if PORTRAIT:
            pw, ph, cw, ch, unit, k = 6.2, 1.9, 1.75, 1.1, 0.4, 0.85
            spec = {"I": (L["cx"], 3.9, 2.5), "II": (L["cx"], 0.1, -1.35)}
        else:
            pw, ph, cw, ch, unit, k = 6.3, 2.8, 1.75, 1.45, 0.5, 1.0
            spec = {"I": (-3.45, 0.65, -1.45), "II": (3.45, 0.65, -1.45)}
        sides = {}
        for key, (x, y, sy) in spec.items():
            S = Side()
            S.key, S.x, S.y, S.sy, S.pw, S.ph, S.cw, S.ch, S.unit, S.k = key, x, y, sy, pw, ph, cw, ch, unit, k
            hyp = key == "I"
            S.col = C_HYP if hyp else C_HPO
            S.s, S.wat, S.beta, S.len, S.on = (ValueTracker(0.0), ValueTracker(80.0), ValueTracker(0.3),
                                               ValueTracker(5.0), ValueTracker(0.0))
            S.dir = -1 if hyp else 1          # -1 water flows out, +1 in
            S.tick = ticker(0.55)
            S.panel = RoundedRectangle(corner_radius=0.2, width=pw, height=ph, fill_color=TINT_HYP if hyp else TINT_HPO,
                                       fill_opacity=1, stroke_color=S.col, stroke_width=3).move_to([x, y, 0])
            S.title = VGroup(am("ቡድን " + key, 32 if not PORTRAIT else 30, weight=BOLD),
                             lat("hypertonic" if hyp else "hypotonic", 32 if not PORTRAIT else 30, color=S.col, weight=BOLD)
                             ).arrange(RIGHT, buff=0.22)
            S.title.move_to([x - pw / 2 + S.title.width / 2 + 0.05, y + ph / 2 + 0.34, 0])
            gap = cw + 0.05
            S.xs = [x - gap, x, x + gap]
            avoid = (x - pw / 2, x + pw / 2, y - ch / 2 - 0.1, y + ch / 2 + 0.1)
            S.sol = scatter([x, y, 0], pw - 0.1, ph - 0.1, 18 if hyp else 2, C_SOL, 0.055, 50 + hyp, avoid)
            S.watd = scatter([x, y, 0], pw - 0.1, ph - 0.1, 10 if hyp else 18, C_WAT, 0.04, 60 + hyp, avoid)
            S.cells = always_redraw(lambda S=S: VGroup(*[plant_cell([xx, S.y, 0], S.cw, S.ch, S.s.get_value(), S.k)
                                                         for xx in S.xs]))
            band = (ph - ch) / 2

            def flow(S=S, band=band):
                g = VGroup()
                a = S.on.get_value()
                if a < 0.01:
                    return g
                for i, xx in enumerate(S.xs):
                    for j in range(4):
                        u = (S.tick.get_value() + j / 4 + 0.13 * i) % 1.0
                        sgn = 1 if j % 2 == 0 else -1
                        y_in = S.y + sgn * S.ch * 0.18
                        y_out = S.y + sgn * (S.ch / 2 + band * 0.75)
                        f = u if S.dir < 0 else 1 - u
                        p = [xx + (j - 1.5) * 0.28, y_in + (y_out - y_in) * f, 0]
                        g.add(Dot(p, radius=0.05 * S.k + 0.005, color=C_WAT).set_opacity(a * np.sin(PI * u)))
                return g.set_z_index(6)
            S.flow = always_redraw(flow)
            S.cx0 = x - pw / 2 + 0.45
            S.clamp = clamp(S.cx0, sy, k)
            S.ref = DashedLine([S.cx0, sy, 0], [S.cx0 + 5.0 * unit, sy, 0], dash_length=0.08, stroke_color=DIM,
                               stroke_width=2, stroke_opacity=0.7)
            S.strip = always_redraw(lambda S=S: strip(S.cx0, S.sy, S.unit * S.len.get_value(), S.beta.get_value(), S.k))
            r1 = VGroup(am("ውሃ", 28, color=C_WAT, weight=BOLD),
                        self.readout("", S.wat, "%", decimals=0, color=C_WAT, size=36 if not PORTRAIT else 32))
            r1.arrange(RIGHT, buff=0.18)
            r2 = VGroup(lat("length", 24, color=POT), self.readout("", S.len, "cm", decimals=1, color=POT,
                                                                   size=36 if not PORTRAIT else 32)).arrange(RIGHT, buff=0.18)
            S.reads = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            S.reads.move_to([x + (1.65 if not PORTRAIT else 1.45), sy, 0])
            top = S.title.get_top()[1] + 0.08
            bot = sy - (1.45 if not PORTRAIT else 0.88)
            S.dim = Rectangle(width=pw + 0.3, height=top - bot, fill_color=BG, fill_opacity=0.66, stroke_width=0
                              ).move_to([x, (top + bot) / 2, 0]).set_z_index(30)
            sides[key] = S
        self.lab = sides
        return sides

    def show_lab(self, rt, banner=False):
        I, II = self.lab["I"], self.lab["II"]
        anims = []
        for S in (I, II):
            anims += [FadeIn(S.panel), FadeIn(S.title, shift=DOWN * 0.15), FadeIn(S.watd), FadeIn(S.sol), FadeIn(S.cells),
                      FadeIn(S.clamp), FadeIn(S.ref), FadeIn(S.strip), FadeIn(S.reads)]
        if banner and not PORTRAIT:
            b = VGroup(lat("osmosis:", 28, color=C_WAT, weight=BOLD), water_mol(1.3), lat("H₂O", 26, color=C_WAT),
                       Arrow(LEFT * 0.5, RIGHT * 0.5, buff=0, color=C_WAT, stroke_width=5),
                       VGroup(*[Dot(radius=0.06, color=C_SOL) for _ in range(6)]).arrange_in_grid(2, 3, buff=0.06),
                       am("ብዙ solute ወዳለበት", 28, color=C_SOL)).arrange(RIGHT, buff=0.18).move_to([0, 3.4, 0])
            anims.append(FadeIn(b, shift=DOWN * 0.2))
        self.sfx("whoosh", -12)
        self.play(*anims, run_time=rt)
        self.add(I.tick, II.tick, I.flow, II.flow)

    def side_arrows(self, S):
        """big water arrows above/below the row of cells: outwards (hypertonic) or inwards (hypotonic)."""
        band = (S.ph - S.ch) / 2
        arrs = VGroup()
        for xx in S.xs:
            for sgn in (1, -1):
                a0 = S.y + sgn * (S.ch / 2 + 0.06)
                a1 = S.y + sgn * (S.ch / 2 + band - 0.1)
                p, q = ([xx, a0, 0], [xx, a1, 0]) if S.dir < 0 else ([xx, a1, 0], [xx, a0, 0])
                arrs.add(Arrow(p, q, buff=0, color=C_WAT, stroke_width=6, max_tip_length_to_length_ratio=0.45))
        return arrs.set_z_index(7)

    def pressure(self, S):
        g = VGroup()
        for xx in S.xs:
            for d, ext in ((UP, S.ch), (DOWN, S.ch), (LEFT, S.cw), (RIGHT, S.cw)):
                p0 = np.array([xx, S.y, 0]) + d * ext * 0.24
                g.add(Arrow(p0, p0 + d * ext * 0.2, buff=0, color=C_HPO, stroke_width=5,
                            max_tip_length_to_length_ratio=0.5))
        return g.set_z_index(8)

    def stamp_on(self, S, text):
        st = stamp(text, S.col, 28)
        st.move_to([S.x + S.pw / 2 - st.width / 2 - 0.05, S.title.get_y(), 0])
        self.sfx("ding", -8)
        self.play(FadeIn(st, scale=1.6), run_time=0.35)
        S.stamp = st
        return st

    def water_go(self, S, rt, s_to, wat_to, arrows=True):
        anims = [S.on.animate.set_value(1.0), S.s.animate.set_value(s_to), S.wat.animate.set_value(wat_to)]
        if arrows:
            S.arrows = self.side_arrows(S)
            anims.append(LaggedStart(*[GrowArrow(a) for a in S.arrows], lag_ratio=0.08))
        self.sfx("whoosh", -14)
        self.play(*anims, run_time=rt)

    def plasmo_label(self, S):
        xx = S.xs[1]
        tgt = np.array([xx + S.cw * 0.4, S.y - S.ch * 0.36, 0])
        t = lat("plasmolysis", 26 if not PORTRAIT else 24, color=C_HYP, weight=BOLD)
        t = VGroup(BackgroundRectangle(t, color=BG, fill_opacity=0.9, buff=0.06), t)
        t.move_to([S.xs[2] + 0.1, S.y - S.ch / 2 - (S.ph - S.ch) / 4, 0]).set_z_index(12)
        ar = Arrow(t.get_left() + RIGHT * 0.05, tgt, buff=0.04, color=C_HYP, stroke_width=4).set_z_index(12)
        self.sfx("pop", -10)
        self.play(FadeIn(t, shift=UP * 0.1), GrowArrow(ar), run_time=0.45)
        return VGroup(t, ar)

    # ------------------------------------------------------------------ YouTube lab beats
    def beat_hyper(self, c):
        self.clear(c.t(0.04))
        self.build_lab()
        I, II = self.lab["I"], self.lab["II"]
        self.show_lab(0.7, banner=True)
        self.play(FadeIn(II.dim), run_time=0.3)
        c.until(self.at(c, "ውጪው"))
        self.play(LaggedStart(*[Indicate(d, color=C_SOL, scale_factor=1.8) for d in I.sol], lag_ratio=0.04), run_time=0.9)
        c.until(self.at(c, "ውሃ ከሴሉ"))
        self.water_go(I, max(1.0, self.at(c, "ቫኩዎሉ") - c.elapsed), -0.5, 71)
        c.until(self.at(c, "ቫኩዎሉ"))
        self.play(I.s.animate.set_value(-0.7), I.wat.animate.set_value(68), run_time=max(0.4, min(1.4, c.left(0.7))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_plasmo(self, c):
        I = self.lab["I"]
        self.play(I.s.animate.set_value(-1.0), I.wat.animate.set_value(64), run_time=min(1.6, c.t(0.2)))
        c.until(self.at(c, "ፕላዝሞሊሲስ"))
        self.plasmo_lab = self.plasmo_label(I)
        c.until(self.at(c, "ድንቹ"))
        self.play(I.beta.animate.set_value(1.2), I.len.animate.set_value(4.6), I.on.animate.set_value(0),
                  FadeOut(I.arrows), run_time=1.3)
        c.until(self.at(c, "ፍላሲድ"))
        self.stamp_on(I, "FLACCID")
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_hypo(self, c):
        I, II = self.lab["I"], self.lab["II"]
        self.play(FadeOut(II.dim), FadeIn(I.dim), run_time=c.t(0.05))
        self.remove(II.dim)
        c.until(self.at(c, "የሴሉ ውስጥ"))
        box = SurroundingRectangle(VGroup(*[Rectangle(width=II.cw, height=II.ch).move_to([xx, II.y, 0]) for xx in II.xs]),
                                   color=C_SOL, buff=0.06, corner_radius=0.1)
        self.play(Create(box), run_time=0.5)
        self.play(FadeOut(box), run_time=0.3)
        c.until(self.at(c, "ውሃ ወደ"))
        self.water_go(II, max(1.0, self.at(c, "ቫኩዎሉ") - c.elapsed), 0.55, 84)
        c.until(self.at(c, "ቫኩዎሉ"))
        self.play(II.s.animate.set_value(0.8), II.wat.animate.set_value(86), run_time=max(0.4, min(1.4, c.left(0.7))))
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_turgid(self, c, tt=False):
        I, II = self.lab["I"], self.lab["II"]
        if not tt:
            self.play(II.s.animate.set_value(1.0), II.wat.animate.set_value(87), run_time=min(1.0, c.t(0.12)))
        c.until(self.at(c, "አጥብቆ" if not tt else "ሴል ዎሉ"))
        pr = self.pressure(II)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[GrowArrow(a) for a in pr], lag_ratio=0.03), run_time=0.6)
        if not tt:
            c.until(self.at(c, "ዎሉ ግን"))
        wb = SurroundingRectangle(VGroup(*[Rectangle(width=II.cw, height=II.ch).move_to([xx, II.y, 0]) for xx in II.xs]),
                                  color=C_WALL, buff=0.1, corner_radius=0.12, stroke_width=5).set_z_index(9)
        ok = VGroup(check_mark(r=0.16), lat("wall", 24, color=C_WALL, weight=BOLD)).arrange(RIGHT, buff=0.1)
        ok = VGroup(BackgroundRectangle(ok, color=BG, fill_opacity=0.9, buff=0.06), ok).set_z_index(12)
        ok.move_to([II.xs[2] + 0.2, II.y - II.ch / 2 - (II.ph - II.ch) / 4, 0])
        self.play(Create(wb), FadeIn(ok, scale=0.6), run_time=0.5)
        c.until(self.at(c, "ድንቹ"))
        self.play(II.beta.animate.set_value(0.0), II.len.animate.set_value(5.3), II.on.animate.set_value(0),
                  FadeOut(II.arrows), FadeOut(wb), run_time=1.1)
        c.until(self.at(c, "ተርጂድ"))
        self.stamp_on(II, "TURGID")
        self.play(FadeOut(I.dim), run_time=max(0.2, min(0.4, c.left(0.4))))
        self.remove(I.dim)
        self.play(Indicate(I.stamp, color=C_HYP), Indicate(II.stamp, color=C_HPO),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok lab beats (one cue per group)
    def beat_tt_hyper(self, c):
        self.clear(c.t(0.04))
        self.build_lab()
        I, II = self.lab["I"], self.lab["II"]
        self.show_lab(0.6)
        self.play(FadeIn(II.dim), run_time=0.25)
        c.until(self.at(c, "ብዙ ጨው"))
        self.play(LaggedStart(*[Indicate(d, color=C_SOL, scale_factor=1.8) for d in I.sol], lag_ratio=0.04), run_time=0.8)
        c.until(self.at(c, "ውሃ ይወጣል"))
        self.water_go(I, max(1.2, self.at(c, "ድንቹ") - c.elapsed), -1.0, 64)
        c.until(self.at(c, "ድንቹ"))
        self.play(I.beta.animate.set_value(0.95), I.len.animate.set_value(4.6), I.on.animate.set_value(0),
                  FadeOut(I.arrows), run_time=1.0)
        c.until(self.at(c, "ፍላሲድ"))
        self.stamp_on(I, "FLACCID")
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_tt_hypo(self, c):
        I, II = self.lab["I"], self.lab["II"]
        self.play(FadeOut(II.dim), FadeIn(I.dim), run_time=c.t(0.05))
        self.remove(II.dim)
        c.until(self.at(c, "ውሃ ወደ"))
        self.water_go(II, max(1.2, self.at(c, "ሴል ዎሉ") - c.elapsed), 1.0, 87)
        self.beat_turgid(c, tt=True)

    # ------------------------------------------------------------------ red blood cell: haemolysis (YouTube)
    def beat_rbc(self, c):
        self.clear(c.t(0.04))
        X, y, pw, ph = 3.45, 0.55, 6.3, 3.3
        P = []
        for k, (x, name, sub, col) in enumerate(((-X, "plant cell", "· ድንች", C_WALL), (X, "red blood cell", "· animal", C_RBC))):
            pan = RoundedRectangle(corner_radius=0.2, width=pw, height=ph, fill_color=TINT_HPO, fill_opacity=1,
                                   stroke_color=C_HPO, stroke_width=3).move_to([x, y, 0])
            ttl = VGroup(lat(name, 32, color=col, weight=BOLD), am(sub, 30)).arrange(RIGHT, buff=0.15)
            ttl.move_to([x - pw / 2 + ttl.width / 2 + 0.05, y + ph / 2 + 0.35, 0])
            hy = lat("hypotonic", 24, color=C_HPO).move_to([x + pw / 2 - 0.85, y + ph / 2 + 0.35, 0])
            wat = scatter([x, y, 0], pw - 0.1, ph - 0.1, 18, C_WAT, 0.04, 70 + k, (x - 1.75, x + 1.75, y - 1.35, y + 1.35))
            sol = scatter([x, y, 0], pw - 0.1, ph - 0.1, 2, C_SOL, 0.055, 80 + k, (x - 1.75, x + 1.75, y - 1.35, y + 1.35))
            P.append(VGroup(pan, ttl, hy, wat, sol))
        sP, g = ValueTracker(0.0), ValueTracker(0.0)
        pc = always_redraw(lambda: plant_cell([-X, y, 0], 2.5, 2.0, sP.get_value(), 1.4))
        rb = always_redraw(lambda: rbc([X, y, 0], 0.72, g.get_value()))
        self.sfx("whoosh", -12)
        self.play(FadeIn(P[0]), FadeIn(P[1]), FadeIn(pc), FadeIn(rb), run_time=0.7)
        c.until(self.at(c, "ቀይ"))
        self.play(Indicate(P[1][1], color=C_RBC), run_time=0.5)
        c.until(self.at(c, "በሃይፖቶኒክ"))
        arrs = VGroup()
        for d in (UP, DOWN, LEFT, RIGHT):
            vert = abs(d[1]) > 0
            arrs.add(Arrow(np.array([-X, y, 0]) + d * (1.55 if vert else 1.95),
                           np.array([-X, y, 0]) + d * (1.12 if vert else 1.42), buff=0, color=C_WAT, stroke_width=6))
        for a in np.linspace(0, TAU, 8, endpoint=False):
            v = np.array([np.cos(a), np.sin(a), 0])
            arrs.add(Arrow(np.array([X, y, 0]) + v * 1.5, np.array([X, y, 0]) + v * 1.14, buff=0, color=C_WAT,
                           stroke_width=6, max_tip_length_to_length_ratio=0.5))
        self.sfx("whoosh", -14)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.05), run_time=0.6)
        self.play(g.animate.set_value(1.0), sP.animate.set_value(1.0),
                  run_time=max(0.8, self.at(c, "ይፈነዳል") - c.elapsed - 0.05), rate_func=linear)
        c.until(self.at(c, "ይፈነዳል"))
        # BURST
        R = 0.72 * 1.42
        ctr = np.array([X, y, 0])
        self.remove(rb)
        frags = VGroup(*[Arc(radius=R, start_angle=a + 0.08, angle=TAU / 9 - 0.16, stroke_color=C_RBC, stroke_width=7,
                             arc_center=ctr) for a in np.linspace(0, TAU, 9, endpoint=False)])
        body = Circle(radius=R, fill_color=C_RBC, fill_opacity=1, stroke_width=0).move_to(ctr)
        rng = np.random.default_rng(3)
        spill = VGroup(*[Dot(ctr + rng.uniform(-0.3, 0.3, 3) * [1, 1, 0], radius=0.05, color=C_RBC) for _ in range(22)])
        pop = lat("POP!", 54, color=C_ACC, weight=BOLD).move_to(ctr).set_z_index(20)
        self.add(body, frags)
        self.sfx("pop", -4)
        anims = [FadeOut(body, scale=1.3), FadeIn(pop, scale=0.4)]
        for f in frags:
            mid = f.point_from_proportion(0.5) - ctr
            anims.append(f.animate.shift(mid / np.linalg.norm(mid) * 0.75).rotate(0.6).set_stroke(opacity=0.45))
        for d in spill:
            a = rng.uniform(0, TAU)
            rr = rng.uniform(0.3, 1.25)
            anims.append(d.animate.move_to(ctr + rr * np.array([np.cos(a), np.sin(a), 0])))
        self.play(*anims, FadeOut(VGroup(*arrs[4:])), run_time=0.6)
        self.play(FadeOut(pop, scale=1.4), run_time=max(0.2, min(0.5, c.left(0.6))))
        self.rbc_bits = dict(X=X, y=y, arrs=arrs)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_haemo(self, c):
        X, y = self.rbc_bits["X"], self.rbc_bits["y"]
        lab = VGroup(lat("haemolysis", 40, color=C_RBC, weight=BOLD),
                     am("animal cell · cell wall የለውም", 26, color=INK)).arrange(DOWN, buff=0.1).move_to([X, -1.9, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(lab, shift=UP * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ድንች ግን"))
        wb = SurroundingRectangle(Rectangle(width=2.6, height=2.1).move_to([-X, y, 0]), color=C_WALL, buff=0.08,
                                  corner_radius=0.12, stroke_width=6)
        okl = VGroup(VGroup(check_mark(r=0.2), lat("cell wall", 34, color=C_WALL, weight=BOLD)).arrange(RIGHT, buff=0.15),
                     am("ይይዘዋል → turgid ብቻ", 26, color=C_HPO)).arrange(DOWN, buff=0.1).move_to([-X, -1.9, 0])
        self.sfx("ding", -10)
        self.play(Create(wb), FadeIn(okl, shift=UP * 0.2), run_time=0.6)
        self.play(Indicate(okl[0], color=C_WALL), Indicate(lab[0], color=C_RBC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ memory hook
    def beat_tip(self, c, short=False):
        head = am("የማስታወሻ ዘዴ" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        t1, t2 = ValueTracker(0.0), ValueTracker(0.0)
        hp = hippo(0.75)
        rows = []
        for word, col, txt, tr in (("HYPER", C_HYP, "ውሃ ይወጣል → ሴሉ ይቀጥናል", t1), ("HYPO", C_HPO, "ውሃ ይገባል → ሴሉ ይወፍራል", t2)):
            w = VGroup(lat(word, 46, color=col, weight=BOLD), lat("-tonic", 28, color=DIM)).arrange(RIGHT, buff=0.06,
                                                                                                  aligned_edge=DOWN)
            ar = Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=DIM, stroke_width=5)
            ph = Rectangle(width=1.6, height=1.25, stroke_width=0, fill_opacity=0)
            t = am(txt, 32, color=INK)
            top = VGroup(w, ar, ph).arrange(RIGHT, buff=0.3)
            tail = VGroup(t, hp).arrange(RIGHT, buff=0.3) if word == "HYPO" else t
            row = VGroup(top, tail).arrange(DOWN, buff=0.25) if PORTRAIT else VGroup(top, tail).arrange(RIGHT, buff=0.35)
            rows.append((row, w, ar, ph, t, tr, col))
        body = VGroup(*[r[0] for r in rows]).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        content = VGroup(head, body).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 1.4)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.1 if PORTRAIT else UP * 0.25))
        cells, arrs = [], []
        for (row, w, ar, ph, t, tr, col), d in zip(rows, (-1, 1)):
            cen = ph.get_center()
            cells.append(always_redraw(lambda cen=cen, tr=tr: plant_cell(cen, 0.95, 0.78, tr.get_value(), 0.6)))
            a = VGroup()
            for sg in (1, -1):
                p0, p1 = cen + UP * sg * 0.43, cen + UP * sg * 0.66
                a.add(Arrow(p0 if d < 0 else p1, p1 if d < 0 else p0, buff=0, color=C_WAT, stroke_width=5,
                            max_tip_length_to_length_ratio=0.5))
            arrs.append(a)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        marks = ("ሃይፐር", "ውሃ ይወጣል", "ሃይፖ", "ውሃ ይገባል") if short else ("ሃይፐር", "ይቀጥናል", "ሃይፖ", "ጉማሬ")
        for i, (row, w, ar, ph, t, tr, col) in enumerate(rows):
            c.until(self.at(c, marks[2 * i]))
            self.sfx("pop", -12)
            self.play(FadeIn(w, shift=RIGHT * 0.2), GrowArrow(ar), FadeIn(cells[i]), run_time=0.4)
            self.play(LaggedStart(*[GrowArrow(a) for a in arrs[i]], lag_ratio=0.2),
                      tr.animate.set_value(-1.0 if i == 0 else 1.0), FadeIn(t, shift=UP * 0.1), run_time=0.9)
            c.until(self.at(c, marks[2 * i + 1]))
            if i == 1:
                self.sfx("sparkle", -10)
                self.play(FadeIn(hp, scale=0.3), run_time=max(0.2, min(0.45, c.left(0.4))))
            else:
                self.play(Indicate(t, color=col, scale_factor=1.05), run_time=0.4)
        self.play(Wiggle(hp), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


def why_chips():
    s = 22 if PORTRAIT else 26
    return {"A": [am("ተገላቢጦሽ ነው (reversed)", s, color=INK)],
            "B": [rbc(ORIGIN, 0.17), am("haemolysis → animal cell ብቻ", s, color=C_RBC, weight=BOLD)],
            "D": [am("hypotonic → turgid (ለውጥ አለ)", s, color=C_HPO, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("hypertonic", "hypotonic"))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "በሃይፐርቶኒክ"))
            self.play(Indicate(self.w_hyper, color=C_HYP, scale_factor=1.2), run_time=0.6)
            c.until(self.at(c, "በሃይፖቶኒክ"))
            self.play(Indicate(self.w_hypo, color=C_HPO, scale_factor=1.2), run_time=max(0.3, min(0.6, c.left(0.5))))
            self.wait(max(1 / 30, c.left(0.5)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("beakers") as c:
            self.clear(c.t(0.05))
            self.beat_beakers(c)
        with self.cue("zoom") as c:
            self.beat_zoom(c)
        with self.cue("hyper") as c:
            self.beat_hyper(c)
        with self.cue("plasmo") as c:
            self.beat_plasmo(c)
        with self.cue("hypo") as c:
            self.beat_hypo(c)
        with self.cue("turgid") as c:
            self.beat_turgid(c)
        with self.cue("rbc") as c:
            self.beat_rbc(c)
        with self.cue("haemo") as c:
            self.beat_haemo(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["hypertonic → ውሃ ይወጣል → flaccid",
                                "hypotonic → ውሃ ይገባል → turgid",
                                "haemolysis → animal cell ብቻ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "Balanced diet · የተመጣጠነ ምግብ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("hypertonic", "hypotonic"))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.w_hyper, color=C_HYP, scale_factor=1.15),
                      Indicate(self.w_hypo, color=C_HPO, scale_factor=1.15), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_hyper") as c:
            self.beat_tt_hyper(c)
        with self.cue("tt_hypo") as c:
            self.beat_tt_hypo(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
