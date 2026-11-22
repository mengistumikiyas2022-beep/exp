"""2017 E.C. Biology · Question 6 — which statement about digestion / absorption in the small intestine is correct?
Answer B: bile emulsifies fats to increase the surface area for lipase.

What the animation shows:
    * hook: a small gut map with the small intestine pulsing, then two equal bubbles "HCl → protein?" and
      "bile → fat?" — the answer is not singled out.
    * the trap (option A): proteins DO become amino acids — but not by hydrochloric acid and amylase.
    * gut map (stomach → small intestine → large intestine, liver + gall bladder, pancreas); a food bolus travels it.
        A: HCl is pinned on the STOMACH; amylase cuts a starch chain ✓ but bounces off a protein chain ✗;
           then pink proteases (pepsin · trypsin · peptidase, each pinned where it works) cut the protein into
           amino acids.
        B: bile is made in the liver, stored in the gall bladder, flows to the duodenum — no enzyme (crossed chomper).
    * the lumen lab: one big fat drop; green bile salts coat it and it splits 1 → 8 → 64 droplets (radius halves each
      time). Live panel: drops 1 → 8 → 64, volume stays 1.0, surface area ×1 → ×2 → ×4 (bar).
      Teal lipase chompers come from the pancreas and bite only at droplet surfaces; a race panel shows the 64
      droplets digested 100 % while one big drop of the same fat reaches only 25 %; droplets turn into fatty acids
      + glycerol.
    * villus: glucose rings → red blood capillary; fatty acids + glycerol → cream lacteal; a starch chain bounces off
      the wall (must be hydrolysed first) — option D.
    * gut map again: water reabsorption is the large intestine's main job; urea leaves through the kidney — option C.
    * answer B, why A / C / D fail (chips), exam tip, recap.
Numbers: splitting a sphere into 8 equal spheres halves the radius and doubles the total surface area (8·¼ = 2);
64 droplets → ×4. The race uses rate ∝ surface area (64 droplets: 100 % while one drop: 25 %), illustrative.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from gut import (C_ACID, C_BILE, C_BLOOD, C_FAT, C_LACT, C_LIPASE, C_PROT, C_SUG, C_WATER, ORG_LI, ORG_SI,  # noqa: E402
                 GutMap, bead_chain, bile_drop, bile_salt, chomper, fat_drop, fatty_acid, flask, glycerol,
                 hex_chain, hexa, kidney, no_sign, scatter_hex, villus, water_drop)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [
    (r"\b[Bb]ile\b|emulsification|emulsifies", C_BILE),
    (r"\blipase\b", C_LIPASE),
    (r"fatty acids|glycerol|\bfats?\b|droplets", C_FAT),
    (r"lacteal", C_LACT),
    (r"proteins?|amino acids|proteases|pepsin|trypsin|peptidase", C_PROT),
    (r"starch|glucose|amylase", C_SUG),
    (r"HCl", C_ACID),
    (r"\bwater\b", C_WATER),
    (r"blood capillary|\bblood\b", C_BLOOD),
    (r"surface( area)?|×2|×4", C_ACC),
]

A_, B_, C_, D_ = 0, 1, 2, 3
FPS = 1 / 30


def bubble(parts, w):
    """hook bubble: icons + a short label, neutral frame (both bubbles look the same)."""
    g = VGroup(*parts).arrange(RIGHT, buff=0.25)
    box = RoundedRectangle(corner_radius=0.22, width=max(w, g.width + 0.5), height=g.height + 0.45, stroke_color=DIM,
                           stroke_width=4, fill_color=C_PANEL, fill_opacity=1)
    return VGroup(box, g.move_to(box))


def chip(parts, col, size_pad=0.22):
    g = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.14, width=g.width + 0.35, height=g.height + size_pad, stroke_color=col,
                           stroke_width=3, fill_color=BG, fill_opacity=0.94)
    return VGroup(box, g.move_to(box)).set_z_index(12)


def pct(tr, col, size):
    """'37 %' live readout."""
    num = DecimalNumber(0, num_decimal_places=0, font_size=size, color=col).set_z_index(20)
    sign = lat("%", size * 0.8, color=col)

    def upd(m):
        m.set_value(tr.get_value())
        for x in m.get_family():
            x.set_z_index(20)
    num.add_updater(upd)
    sign.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.08))
    return VGroup(num, sign)


class Lab:
    pass


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            g = GutMap(0.6).move_to([L["cx"], 3.05, 0])
            b1 = bubble([flask(0.65), bead_chain(4, r=0.11), lat("HCl → protein?", 30, color=INK, weight=BOLD)], 6.0)
            b2 = bubble([bile_drop(0.2), fat_drop(0.28), lat("bile → fat?", 30, color=INK, weight=BOLD)], 6.0)
            fit(b1)
            fit(b2)
            b1.move_to([L["cx"], 0.2, 0])
            orr = am("ወይስ", 30, color=DIM).move_to([L["cx"], -0.68, 0])
            b2.move_to([L["cx"], -1.55, 0])
            title = None
        else:
            g = GutMap(0.72).move_to([-4.3, -0.15, 0])
            b1 = bubble([flask(0.75), bead_chain(4, r=0.12), lat("HCl → protein?", 34, color=INK, weight=BOLD)], 6.6)
            b2 = bubble([bile_drop(0.22), fat_drop(0.32), lat("bile → fat?", 34, color=INK, weight=BOLD)], 6.6)
            b1.move_to([2.4, 1.15, 0])
            b2.move_to([2.4, -1.55, 0])
            orr = am("ወይስ", 32, color=DIM).move_to([2.4, -0.2, 0])
            title = am("ትንሹ አንጀት ውስጥ፣ የትኛው?", 44, weight=BOLD).move_to([2.4, 2.9, 0])
        q = lat("?", 70 if not PORTRAIT else 56, color=C_ACC, weight=BOLD).move_to(g.at("si") + RIGHT * 0.1)
        q.set_z_index(10)
        self.sfx("whoosh", -12)
        self.play(FadeIn(g, scale=0.9), *([FadeIn(title, shift=DOWN * 0.2)] if title else []), run_time=0.45)
        self.sfx("pop", -10)
        self.play(g.si[1].animate.set_stroke(C_ACC, width=g.si[1].get_stroke_width() + 3), FadeIn(q, scale=0.5),
                  run_time=0.4)
        self.play(Indicate(q, color=C_ACC, scale_factor=1.3), run_time=0.45)
        c.until(self.at(c, "አሲድ"))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.35)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(orr), FadeIn(b2, shift=UP * 0.2), run_time=0.35)
        self.play(Wiggle(b1, scale_value=1.06), Wiggle(b2, scale_value=1.06), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ question card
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

    def words_in_row(self, i, words):
        out = VGroup()
        for line in self.opts[i][2]:
            for w in words:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
        return out

    def beat_trap(self, c):
        A = self.opts[A_]
        self.play(A[0].animate.set_stroke(C_BAD, width=5), *[self.opts[j].animate.set_opacity(0.4) for j in (B_, C_, D_)],
                  run_time=c.t(0.08))
        s = 22 if PORTRAIT else 26
        c.until(self.at(c, "ፕሮቲን"))
        ch = self.row_chip(A_, [bead_chain(3, r=0.08), lat("protein → amino acids", s, color=C_PROT, weight=BOLD),
                                am("እውነት ✓", s, color=C_GOOD, weight=BOLD)], color=C_GOOD, cover=0.6)
        self.sfx("pop", -10)
        self.play(FadeIn(ch, shift=LEFT * 0.2), run_time=0.5)
        c.until(self.at(c, "ግን"))
        und = VGroup(*[Underline(g, color=C_BAD, stroke_width=5, buff=0.04)
                       for g in self.words_in_row(A_, ("hydrochloric acid", "amylase"))])
        ch2 = self.row_chip(A_, [lat("HCl", s, color=C_ACID, weight=BOLD), lat("+", s, color=INK),
                                 lat("amylase", s, color=C_SUG, weight=BOLD), am("አይደሉም ✗", s, color=C_BAD, weight=BOLD)],
                            color=C_BAD, cover=0.6)
        self.sfx("pop", -10)
        self.play(Transform(ch, ch2), Create(und), run_time=0.5)
        self.play(Indicate(ch, color=C_BAD, scale_factor=1.06), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ gut map (YouTube)
    def map_label(self, en, amh, anchor, y, col=INK, x=-1.75):
        t = VGroup(lat(en, 24, color=col, weight=BOLD), am(amh, 20, color=DIM)).arrange(DOWN, buff=0.04,
                                                                                    aligned_edge=LEFT)
        t.move_to([x + t.width / 2, y, 0])
        ln = Line(anchor, t.get_left() + LEFT * 0.1, stroke_color=DIM, stroke_width=2)
        dot = Dot(anchor, radius=0.05, color=INK)
        return VGroup(ln, dot, t).set_z_index(8)

    def build_map(self):
        g = GutMap(0.95).move_to([-4.0, 0.1, 0])
        self.gmap = g
        self.lab_st = self.map_label("stomach", "ጨጓራ", g.at("stomach"), 1.75)
        self.lab_si = self.map_label("small intestine", "ትንሹ አንጀት", g.at("si"), -0.95)
        self.lab_li = self.map_label("large intestine", "ትልቁ አንጀት", g.at("li_desc") + LEFT * 0.0, -2.2)
        return g

    def beat_map(self, c):
        self.clear(c.t(0.05))
        g = self.build_map()
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(p, scale=0.95) for p in g], lag_ratio=0.12), run_time=min(1.2, c.t(0.15)))
        bol = Circle(radius=0.16, fill_color="#A16207", fill_opacity=1, stroke_color="#FDE68A", stroke_width=2)
        bol.move_to(g.eso[1].get_start()).set_z_index(9)
        self.play(FadeIn(bol, scale=0.5), run_time=0.25)
        c.until(self.at(c, "ከጨጓራ"))
        self.play(MoveAlongPath(bol, g.eso[1]), run_time=0.35)
        self.play(bol.animate.move_to(g.at("stomach")), FadeIn(self.lab_st, shift=LEFT * 0.2),
                  g.stomach.animate.set_stroke(C_ACC, width=5), run_time=0.45)
        c.until(self.at(c, "ወደ ትንሹ"))
        self.play(g.stomach.animate.set_stroke("#9D174D", width=3), bol.animate.move_to(g.si[1].get_start()), run_time=0.25)
        self.play(MoveAlongPath(bol, g.si[1]), FadeIn(self.lab_si, shift=LEFT * 0.2),
                  g.si[1].animate.set_stroke(C_ACC), run_time=min(1.6, max(0.6, self.at(c, "ወደ ትልቁ") - c.elapsed - 0.1)))
        self.play(g.si[1].animate.set_stroke(ORG_SI), run_time=0.2)
        c.until(self.at(c, "ወደ ትልቁ"))
        self.play(MoveAlongPath(bol, g.li[1]), FadeIn(self.lab_li, shift=LEFT * 0.2), run_time=max(0.5, min(1.4, c.left(0.6))))
        self.play(FadeOut(bol), run_time=0.2)
        self.remove(bol)
        self.wait(max(FPS, c.left(0.5)))

    def beat_stomach(self, c):
        g = self.gmap
        x0 = 1.0
        hcl = chip([flask(0.42), lat("HCl", 26, color=C_ACID, weight=BOLD), am("ጨጓራ ውስጥ", 20, color=DIM)], C_ACID)
        hcl.move_to([-1.75 + hcl.width / 2, 0.95, 0])
        hln = Line(g.at("stomach") + DOWN * 0.25, hcl.get_left(), stroke_color=C_ACID, stroke_width=3).set_z_index(7)
        c.until(self.at(c, "በጨጓራ") - 0.6)
        self.sfx("pop", -10)
        self.play(FadeIn(hcl, shift=LEFT * 0.2), Create(hln), Indicate(g.stomach, color=C_ACID, scale_factor=1.06),
                  run_time=0.6)
        self.hcl = VGroup(hcl, hln)
        # amylase panel
        c.until(self.at(c, "አሚሌዝ"))
        amy = VGroup(chomper(0.26, C_SUG), lat("amylase", 30, color=C_SUG, weight=BOLD)).arrange(RIGHT, buff=0.2)
        amy.move_to([x0 + 0.5 + amy.width / 2, 2.75, 0])
        st = hex_chain(6, 0.17).move_to([3.9, 1.55, 0])
        st_l = lat("starch", 24, color=C_SUG, weight=BOLD).next_to(st, UP, buff=0.18, aligned_edge=LEFT)
        pr = bead_chain(6, 0.15).move_to([3.9, -0.2, 0])
        pr_l = lat("protein", 24, color=C_PROT, weight=BOLD).next_to(pr, UP, buff=0.18, aligned_edge=LEFT)
        self.sfx("pop", -12)
        self.play(FadeIn(amy, shift=DOWN * 0.2), FadeIn(st), FadeIn(st_l), FadeIn(pr), FadeIn(pr_l), run_time=0.5)
        # amylase cuts starch into pairs
        e1 = chomper(0.2, C_SUG).move_to(st.get_top() + UP * 0.45)
        self.play(FadeIn(e1, scale=0.5), run_time=0.2)
        cuts = [1, 3]
        for k in cuts:
            self.play(e1.animate.move_to(st[0][k].get_center() + UP * 0.12), run_time=0.18)
            self.play(FadeOut(st[0][k]), run_time=0.1)
        rings = st[1]
        self.play(VGroup(rings[0], rings[1]).animate.shift(LEFT * 0.3), VGroup(rings[4], rings[5]).animate.shift(RIGHT * 0.3),
                  e1.animate.shift(UP * 0.3), run_time=0.3)
        ok = check_mark(r=0.2).move_to([6.5, 1.55, 0])
        self.play(FadeIn(ok, scale=0.4), run_time=0.2)
        c.until(self.at(c, "ፕሮቲንን"))
        e2 = chomper(0.2, C_SUG).move_to(pr.get_top() + UP * 0.6 + LEFT * 0.5)
        self.play(FadeIn(e2, scale=0.5), run_time=0.2)
        self.play(e2.animate.move_to(pr[1][2].get_top() + UP * 0.2), run_time=0.25)
        self.play(e2.animate(rate_func=there_and_back).shift(UP * 0.5 + RIGHT * 0.2), Wiggle(pr, scale_value=1.04),
                  run_time=0.45)
        bad = x_mark(r=0.2).move_to([6.5, -0.2, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(bad, scale=0.4), e2.animate.shift(UP * 0.7).set_opacity(0.3), run_time=max(0.25, min(0.5, c.left(0.5))))
        self.st_panel = VGroup(amy, st, st_l, e1, ok)
        self.pr_panel = VGroup(pr, pr_l, e2, bad)
        self.wait(max(FPS, c.left(0.5)))

    def beat_protease(self, c):
        pr, pr_l, e2, bad = self.pr_panel
        self.play(FadeOut(e2), FadeOut(bad), self.st_panel.animate.set_opacity(0.3), run_time=c.t(0.06))
        self.remove(e2, bad)
        c.until(self.at(c, "ፕሮቲዬዞች"))
        title = VGroup(chomper(0.22, C_PROT), lat("proteases", 28, color=C_PROT, weight=BOLD)).arrange(RIGHT, buff=0.2)
        title.move_to([1.5 + title.width / 2, -0.95, 0])
        self.sfx("pop", -12)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.3)
        names = (("pepsin", "ጨጓራ ውስጥ"), ("trypsin", "ከቆሽት"), ("peptidase", "ትንሹ አንጀት"))
        marks = ("ፔፕሲን", "ትሪፕሲንና", "ፔፕቲዴዝ")
        bonds = [pr[0][1], pr[0][3], pr[0][4]]
        eaters = VGroup()
        for k, ((nm, place), mk, bd) in enumerate(zip(names, marks, bonds)):
            c.until(self.at(c, mk) - 0.1)
            en = chomper(0.16, C_PROT).rotate(PI / 2).move_to(bd.get_center() + DOWN * 0.2)
            leg = VGroup(chomper(0.12, C_PROT), lat(nm, 22, color=C_PROT, weight=BOLD), am(place, 18, color=DIM)
                         ).arrange(RIGHT, buff=0.15)
            leg.move_to([1.6 + leg.width / 2, -1.5 - 0.45 * k, 0])
            self.sfx("pop", -12)
            self.play(FadeIn(en, shift=UP * 0.3), FadeIn(leg, shift=LEFT * 0.2), run_time=0.25)
            self.play(FadeOut(bd), run_time=0.1)
            eaters.add(en)
        # every bond is cut: single amino acids spread out
        beads = pr[1]
        tg = [np.array([2.5 + 0.7 * i, -0.2 + (0.15 if i % 2 else -0.15), 0]) for i in range(len(beads))]
        aa = VGroup(lat("amino acids", 24, color=C_PROT, weight=BOLD), check_mark(r=0.15)).arrange(RIGHT, buff=0.15)
        aa.move_to(pr_l.get_left() + RIGHT * aa.width / 2)
        self.sfx("ding", -12)
        self.play(*[FadeOut(b) for b in pr[0] if b not in bonds], *[b.animate.move_to(p) for b, p in zip(beads, tg)],
                  FadeOut(eaters), Transform(pr_l, aa), run_time=max(0.3, min(0.7, c.left(0.7))))
        self.wait(max(FPS, c.left(0.5)))

    def beat_bile(self, c):
        g = self.gmap
        keep = [g, *g.submobjects, self.lab_st, self.lab_si, self.lab_li]
        self.clear(c.t(0.05), keep=keep)
        lv = self.map_label("liver", "ጉበት", g.at("liver") + UP * 0.2, 3.35, col="#FDBA74", x=-6.75)
        lv[0].put_start_and_end_on(g.at("liver") + UP * 0.2, lv[2].get_bottom() + DOWN * 0.05)
        gb = self.map_label("gall bladder", "ሐሞት ከረጢት", g.at("gb"), -0.15, col=C_BILE, x=-6.75)
        gb[0].put_start_and_end_on(g.at("gb"), gb[2].get_top() + UP * 0.05)
        c.until(self.at(c, "በጉበት"))
        self.sfx("pop", -12)
        self.play(FadeIn(lv, shift=DOWN * 0.2), Indicate(g.liver, color="#FDBA74", scale_factor=1.05), run_time=0.5)
        # bile is made in the liver and trickles into the gall bladder
        drops = VGroup(*[Dot(g.at("liver") + np.array([0.3 * (i - 2), 0.15 * ((i % 2) - 0.5), 0]), radius=0.06,
                             color=C_BILE).set_z_index(9) for i in range(5)])
        self.play(FadeIn(drops), run_time=0.25)
        c.until(self.at(c, "የሚጠራቀመው"))
        self.play(LaggedStart(*[d.animate(path_arc=0.6).move_to(g.at("gb")) for d in drops], lag_ratio=0.12),
                  FadeIn(gb, shift=RIGHT * 0.2), run_time=0.8)
        self.play(g.gb.animate.scale(1.15).set_fill("#84CC16"), FadeOut(drops), run_time=0.3)
        self.remove(drops)
        flow = VGroup(*[Dot(g.duct.get_start(), radius=0.06, color=C_BILE).set_z_index(9) for _ in range(3)])
        self.play(LaggedStart(*[MoveAlongPath(d, g.duct) for d in flow], lag_ratio=0.3), run_time=0.6)
        self.play(*[d.animate.move_to(g.at("duo") + np.array([0.08 * i, 0, 0])) for i, d in enumerate(flow)], run_time=0.25)
        # no enzyme
        c.until(self.at(c, "ኢንዛይም"))
        big = bile_drop(0.55)
        nm = lat("bile", 48, color=C_BILE, weight=BOLD)
        en = chomper(0.32, "#94A3B8")
        ns = no_sign(en, w=6)
        row = VGroup(VGroup(en, ns), VGroup(lat("no enzyme", 30, color=INK, weight=BOLD),
                                            am("ኢንዛይም የለውም", 26, color=DIM)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                     ).arrange(RIGHT, buff=0.3)
        card = VGroup(VGroup(big, nm).arrange(RIGHT, buff=0.35), row).arrange(DOWN, buff=0.45).move_to([3.9, 1.0, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(card[0], scale=0.8), run_time=0.35)
        self.play(FadeIn(row[0], scale=0.6), FadeIn(row[1], shift=LEFT * 0.2), run_time=0.4)
        self.play(Wiggle(row[0], scale_value=1.15), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ lumen lab: emulsification
    def build_lumen(self):
        S = Lab()
        if PORTRAIT:
            S.c, S.w, S.h, S.R = np.array([L["cx"], 3.05, 0]), 6.3, 3.6, 0.85
        else:
            S.c, S.w, S.h, S.R = np.array([-2.35, 0.25, 0]), 8.6, 4.7, 1.1
        x0, x1 = S.c[0] - S.w / 2, S.c[0] + S.w / 2
        yt, yb = S.c[1] + S.h / 2, S.c[1] - S.h / 2

        def band(y_edge, sign):
            xs = np.linspace(x0, x1, 120)
            edge = [np.array([x, y_edge - sign * 0.09 * (1 + np.cos(x * 7.0)), 0]) for x in xs]
            far = [np.array([x1, y_edge + sign * 0.22, 0]), np.array([x0, y_edge + sign * 0.22, 0])]
            m = VMobject(fill_color=ORG_SI, fill_opacity=0.85, stroke_color="#9F1239", stroke_width=3)
            m.set_points_as_corners(edge + far + [edge[0]])
            return m
        S.walls = VGroup(band(yt, 1), band(yb, -1))
        dx = S.c[0] - S.w * 0.36
        S.duct_mouth = np.array([dx, yt - 0.2, 0])
        S.duct = VGroup(Rectangle(width=0.32, height=0.36, fill_color=C_BILE, fill_opacity=1, stroke_width=0
                                  ).move_to([dx, yt + 0.05, 0]),
                        bile_drop(0.13).move_to([dx + 0.42, yt - 0.35, 0]),
                        lat("bile", 22 if PORTRAIT else 26, color=C_BILE, weight=BOLD).move_to([dx + 0.95, yt - 0.33, 0]))
        S.name = None
        if not PORTRAIT:
            S.name = VGroup(lat("small intestine", 24, color=ORG_SI, weight=BOLD), am("· ትንሹ አንጀት ውስጥ", 22, color=DIM)
                            ).arrange(RIGHT, buff=0.15).move_to([S.c[0], yt + 0.55, 0])
        S.big = fat_drop(S.R).move_to(S.c).set_z_index(5)
        self.lab = S
        return S

    def lumen_mobs(self):
        S = self.lab
        return [S.walls, S.duct] + ([S.name] if S.name is not None else [])

    def droplets(self, n, r, seed=1):
        S = self.lab
        pts = scatter_hex(S.c, S.w - 0.5, S.h - 0.75, n, 2.35 * r, seed=seed)
        return [fat_drop(r, coat=C_BILE).move_to(p).set_z_index(4) for p in pts]

    def split(self, parents, kids, rt):
        """each parent drop breaks into the kids nearest to it (kids start hidden inside their parent)."""
        cap = int(np.ceil(len(kids) / len(parents)))
        load = [0] * len(parents)
        starts = []
        rng = np.random.default_rng(len(kids))
        for k in kids:
            order = np.argsort([np.linalg.norm(k.get_center() - p.get_center()) for p in parents])
            j = next(j for j in order if load[j] < cap)
            load[j] += 1
            pr = parents[j]
            starts.append(pr.get_center() + rng.uniform(-0.35, 0.35, 3) * np.array([pr.width / 2, pr.height / 2, 0]))
        ends = [k.get_center() for k in kids]
        for k, s in zip(kids, starts):
            k.move_to(s).scale(0.5)
        self.add(*kids)
        self.play(*[p.animate.scale(0.7).set_opacity(0) for p in parents],
                  *[k.animate.scale(2.0).move_to(e) for k, e in zip(kids, ends)], run_time=rt)
        self.remove(*parents)

    def beat_emulsify(self, c, tt=False):
        """YouTube 'emulsify' and TikTok 'tt_bile': bile salts coat the big fat drop, it breaks into 8 droplets."""
        self.clear(c.t(0.05))
        S = self.build_lumen()
        self.sfx("whoosh", -12)
        self.play(FadeIn(S.walls), *[FadeIn(m) for m in self.lumen_mobs()[1:]], FadeIn(S.big, scale=0.6),
                  run_time=min(0.7, c.t(0.08)))
        if tt:   # "bile has no enzyme"
            en = chomper(0.22, "#94A3B8")
            tag = chip([VGroup(en, no_sign(en, w=5)), lat("no enzyme", 24, color=INK, weight=BOLD)], C_BILE)
            tag.next_to(S.duct[2], RIGHT, buff=0.25)
            self.sfx("pop", -12)
            self.play(FadeIn(tag, shift=LEFT * 0.2), run_time=0.35)
            S.tag = tag
            c.until(self.at(c, "ትልቁን"))
        # bile salts come out of the duct and coat the drop, tails into the fat
        n = 14
        salts = []
        for i in range(n):
            th = 2 * PI * i / n + 0.2
            m = bile_salt(0.9 if not PORTRAIT else 0.8)
            m.rotate(th - PI / 2, about_point=m[1].get_center())
            m.shift(S.c + (S.R + 0.07) * np.array([np.cos(th), np.sin(th), 0]) - m[1].get_center())
            salts.append(m.set_z_index(6))
        starts = [m.copy().move_to(S.duct_mouth) for m in salts]
        self.add(*starts)
        self.play(LaggedStart(*[Transform(s, m, path_arc=0.7) for s, m in zip(starts, salts)], lag_ratio=0.06),
                  run_time=min(1.3, max(0.6, self.at(c, "ጠብታዎች") - c.elapsed - 0.5)))
        self.play(S.big.animate(rate_func=wiggle).scale(1.06), *[s.animate(rate_func=wiggle).scale(1.06) for s in starts],
                  run_time=0.4)
        c.until(self.at(c, "ጠብታዎች") - 0.2)
        r8 = S.R / 2
        kids = self.droplets(8, r8, seed=3)
        self.sfx("pop", -8)
        self.play(*[FadeOut(s) for s in starts], run_time=0.15)
        self.remove(*starts)
        self.split([S.big], kids, 0.7)
        S.drops = kids
        if not tt:
            c.until(self.at(c, "ኢሙልሲፊኬሽን"))
            word = VGroup(lat("emulsification", 40, color=C_BILE, weight=BOLD), am("ኢሙልሲፊኬሽን", 26, color=DIM)
                          ).arrange(DOWN, buff=0.08)
            word.move_to([4.6, 0.25, 0])
            self.sfx("sparkle", -10)
            self.play(Write(word[0]), FadeIn(word[1]), run_time=0.7)
            S.word = word
        self.play(LaggedStart(*[Indicate(k, color=C_BILE, scale_factor=1.12) for k in kids], lag_ratio=0.08),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ surface area panel
    def build_panel(self):
        S = self.lab
        sz = 26 if PORTRAIT else 28
        S.n_tr, S.a_tr = ValueTracker(1), ValueTracker(1.0)
        if PORTRAIT:
            x0, x1, ys = -3.35, 2.75, [0.6, -0.25, -1.1, -1.65]
        else:
            x0, x1, ys = 2.75, 6.85, [2.15, 1.0, -0.15, -0.95]

        def row(en, amh, col, val, y):
            lab = VGroup(lat(en, sz, color=col, weight=BOLD), am(amh, sz - 8, color=DIM)).arrange(DOWN, buff=0.04,
                                                                                            aligned_edge=LEFT)
            lab.move_to([x0 + lab.width / 2, y, 0])
            val.move_to([x1 - val.width / 2, y, 0])
            return VGroup(lab, val)
        n_ro = self.readout("", S.n_tr, "", decimals=0, color=C_FAT, size=sz + 16)
        r0 = row("fat drops", "የስብ ጠብታዎች", C_FAT, n_ro, ys[0])
        vol = lat("1.0", sz + 10, color=INK, weight=BOLD)
        r1 = row("total volume", "ጠቅላላ መጠን", INK, vol, ys[1])
        a_ro = VGroup(lat("×", sz + 6, color=C_ACC, weight=BOLD), self.readout("", S.a_tr, "", decimals=1, color=C_ACC,
                                                                               size=sz + 10)).arrange(RIGHT, buff=0.08)
        r2 = row("surface area", "የገጽ ስፋት", C_ACC, a_ro, ys[2])
        bw = x1 - x0
        track = RoundedRectangle(corner_radius=0.12, width=bw, height=0.24, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PANEL, fill_opacity=1).move_to([(x0 + x1) / 2, ys[3], 0])

        def mk():
            w = bw * S.a_tr.get_value() / 4.0
            return RoundedRectangle(corner_radius=0.1, width=max(0.05, w), height=0.18, fill_color=C_ACC, fill_opacity=1,
                                    stroke_width=0).move_to([x0 + max(0.05, w) / 2, ys[3], 0]).set_z_index(2)
        fill = always_redraw(mk)
        ticks = VGroup(*[VGroup(Line([x0 + bw * k / 4, ys[3] - 0.18, 0], [x0 + bw * k / 4, ys[3] - 0.28, 0],
                                     stroke_color=DIM, stroke_width=2),
                                lat(f"×{k}", 16, color=DIM).move_to([x0 + bw * k / 4, ys[3] - 0.42, 0])) for k in (1, 2, 4)])
        S.panel = VGroup(r0, r1, r2, track, ticks)
        S.fill = fill
        S.vol_tick_pos = vol.get_left() + LEFT * 0.35
        return S.panel

    def beat_area(self, c):
        S = self.lab
        drops8 = S.drops
        keep = self.lumen_mobs() + drops8
        if getattr(S, "tag", None) is not None:
            self.drop(S.tag, rt=0.2)
        if getattr(S, "word", None) is not None:
            self.drop(S.word, rt=0.2)
        panel = self.build_panel()
        ghost = DashedVMobject(Circle(radius=S.R, stroke_color=C_FAT, stroke_width=3), num_dashes=30).move_to(S.c)
        ghost.set_z_index(7)
        self.play(FadeIn(panel, shift=LEFT * 0.2), FadeIn(ghost), run_time=min(0.6, c.t(0.08)))
        self.add(S.fill)
        c.until(self.at(c, "አልተቀየረም") - 0.3)
        tk = check_mark(r=0.17).move_to(S.vol_tick_pos).set_z_index(10)
        self.sfx("ding", -14)
        self.play(FadeIn(tk, scale=0.4), Indicate(panel[1], color=C_GOOD, scale_factor=1.05), run_time=0.45)
        c.until(self.at(c, "ሁለት"))
        self.sfx("pop", -10)
        self.play(S.n_tr.animate.set_value(8), S.a_tr.animate.set_value(2.0), FadeOut(ghost),
                  *[d.animate(rate_func=there_and_back).scale(1.12) for d in drops8], run_time=0.8)
        self.remove(ghost)
        c.until(self.at(c, "አራት") - 0.35)
        kids = self.droplets(64, S.R / 4, seed=5)
        self.sfx("pop", -8)
        # split 8 → 64 while the counters climb
        cap = 8
        load = [0] * len(drops8)
        rng = np.random.default_rng(9)
        ends = [k.get_center() for k in kids]
        for k in kids:
            order = np.argsort([np.linalg.norm(k.get_center() - p.get_center()) for p in drops8])
            j = next(j for j in order if load[j] < cap)
            load[j] += 1
            k.move_to(drops8[j].get_center() + rng.uniform(-0.3, 0.3, 3) * np.array([S.R / 2, S.R / 2, 0])).scale(0.5)
        self.add(*kids)
        self.play(*[p.animate.scale(0.7).set_opacity(0) for p in drops8],
                  *[k.animate.scale(2.0).move_to(e) for k, e in zip(kids, ends)],
                  S.n_tr.animate.set_value(64), S.a_tr.animate.set_value(4.0), run_time=0.9)
        self.remove(*drops8)
        S.drops = kids
        self.play(Indicate(panel[2], color=C_ACC, scale_factor=1.08), run_time=max(0.3, min(0.8, c.left(0.6))))
        S.vtick = tk
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ lipase race
    def beat_lipase(self, c, tt=False):
        S = self.lab
        sz = 26 if PORTRAIT else 28
        self.drop(S.panel, S.fill, getattr(S, "vtick", None), rt=0.25)
        if PORTRAIT:
            x0, x1, ys = -3.35, 2.75, [0.6, -0.3, -1.25]
        else:
            x0, x1, ys = 2.75, 6.85, [2.2, 0.9, -0.55]
        head = VGroup(chomper(0.24), VGroup(lat("lipase", sz + 4, color=C_LIPASE, weight=BOLD),
                                            am("ከቆሽት (pancreas) ይመጣል", sz - 10, color=DIM)
                                            ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)).arrange(RIGHT, buff=0.18)
        head.move_to([x0 + head.width / 2, ys[0], 0])
        bw = x1 - x0 - 1.1
        bars, trs = VGroup(), []
        for k, (txt, y) in enumerate(((" 1 big drop", ys[1]), (" 64 droplets", ys[2]))):
            icon = fat_drop(0.2 if k == 0 else 0.09, coat=None if k == 0 else C_BILE)
            if k == 1:
                icon = VGroup(*[fat_drop(0.07, coat=C_BILE).shift(np.array([0.16 * (i % 3), 0.15 * (i // 3), 0]))
                                for i in range(6)])
            lab = VGroup(icon, lat(txt, sz - 4, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.12)
            lab.move_to([x0 + lab.width / 2, y + 0.3, 0])
            track = RoundedRectangle(corner_radius=0.12, width=bw, height=0.26, stroke_color=DIM, stroke_width=2,
                                     fill_color=C_PANEL, fill_opacity=1).move_to([x0 + bw / 2, y - 0.17, 0])
            tr = ValueTracker(0.0)

            def mk(tr=tr, y=y):
                w = bw * tr.get_value() / 100
                if w < 0.03:
                    return VGroup()
                return RoundedRectangle(corner_radius=0.1, width=w, height=0.2, fill_color=C_LIPASE, fill_opacity=1,
                                        stroke_width=0).move_to([x0 + w / 2, y - 0.17, 0]).set_z_index(2)
            p = pct(tr, C_LIPASE, sz + 8).move_to([x1 - 0.5, y - 0.17, 0])
            bars.add(VGroup(lab, track, p))
            trs.append((tr, always_redraw(mk)))
        self.sfx("pop", -12)
        self.play(FadeIn(head, shift=LEFT * 0.2), FadeIn(bars, shift=LEFT * 0.2), run_time=0.45)
        self.add(*[f for _, f in trs])
        # chompers arrive and sit on droplet surfaces
        drops = S.drops
        rng = np.random.default_rng(4)
        targets = [drops[i] for i in sorted(rng.choice(len(drops), 9, replace=False))]
        side = S.c + RIGHT * (S.w / 2 + 0.3)
        ch = [chomper(0.15 if PORTRAIT else 0.17).move_to(side + UP * (0.4 * (i - 4))).set_z_index(9) for i in range(9)]
        if not tt:
            c.until(self.at(c, "የሚሰራው") - 0.3)
        self.play(LaggedStart(*[FadeIn(x) for x in ch], lag_ratio=0.05), run_time=0.3)
        self.play(*[x.animate.move_to(d.get_center() + RIGHT * (d.width / 2 + 0.08)).rotate(PI) for x, d in zip(ch, targets)],
                  run_time=0.6)
        if not tt:
            c.until(self.at(c, "ብዙ ገጽ") - 0.2)
        # race: rate ∝ surface area. Droplets vanish into fatty acids + glycerol
        prods = VGroup()
        for i, d in enumerate(drops):
            p = fatty_acid(0.55).move_to(d.get_center() + np.array([0.04 * (i % 3), 0, 0]))
            if i % 4 == 0:
                p = VGroup(p, glycerol(0.5).next_to(p, RIGHT, buff=0.04))
            prods.add(p.set_z_index(3))
        order = list(np.random.default_rng(6).permutation(len(drops)))
        rt = max(1.0, min(2.2, c.left(0.55)))
        self.play(LaggedStart(*[AnimationGroup(drops[i].animate.scale(0.05).set_opacity(0), FadeIn(prods[i]))
                                for i in order], lag_ratio=0.03),
                  *[x.animate(rate_func=there_and_back_with_pause).scale(1.25) for x in ch],
                  trs[1][0].animate.set_value(100), trs[0][0].animate.set_value(25), run_time=rt)
        self.remove(*drops)
        res = VGroup(fatty_acid(0.9), lat("fatty acids", sz - 4, color=C_FAT, weight=BOLD), lat("+", sz, color=INK),
                     glycerol(0.8), lat("glycerol", sz - 4, color=C_FAT, weight=BOLD)).arrange(RIGHT, buff=0.12)
        res = VGroup(BackgroundRectangle(res, color=BG, fill_opacity=0.9, buff=0.12), res).set_z_index(14)
        res.move_to(S.c + DOWN * (S.h / 2 - 0.5))
        self.sfx("ding", -12)
        self.play(FadeIn(res, shift=UP * 0.2), Indicate(bars[1][2], color=C_GOOD, scale_factor=1.2),
                  run_time=max(0.3, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ villus (YouTube)
    def beat_villus(self, c):
        self.clear(c.t(0.05))
        vc = np.array([-3.4, -0.45, 0])
        V = villus(4.6, 2.3).move_to(vc)
        self.vil = V
        cap_lbl = VGroup(lat("blood capillary", 22, color=C_BLOOD, weight=BOLD), am("የደም ካፒላሪ", 18, color=DIM)
                         ).arrange(DOWN, buff=0.03).move_to(vc + np.array([-2.35, 0.4, 0]))
        lac_lbl = VGroup(lat("lacteal", 22, color=C_LACT, weight=BOLD), am("ላክቲያል", 18, color=DIM)
                         ).arrange(DOWN, buff=0.03).move_to(vc + np.array([-2.35, -1.0, 0]))
        cl = Arrow(cap_lbl.get_right(), vc + np.array([-0.72, 0.3, 0]), color=C_BLOOD, stroke_width=3, buff=0.08,
                   max_tip_length_to_length_ratio=0.15)
        ll = Arrow(lac_lbl.get_right(), vc + np.array([-0.2, -1.0, 0]), color=C_LACT, stroke_width=3, buff=0.08,
                   max_tip_length_to_length_ratio=0.15)
        name = VGroup(lat("villus", 30, color=ORG_SI, weight=BOLD), am("ቪለስ", 22, color=DIM)).arrange(RIGHT, buff=0.15)
        name.move_to(vc + UP * 2.75)
        self.sfx("whoosh", -12)
        self.play(GrowFromEdge(V, DOWN), FadeIn(name), run_time=min(1.0, c.t(0.15)))
        self.play(FadeIn(cap_lbl), GrowArrow(cl), FadeIn(lac_lbl), GrowArrow(ll), run_time=0.5)
        self.vil_lbls = VGroup(cap_lbl, cl, lac_lbl, ll, name)
        # legend column on the right
        self.leg_x = 0.6
        c.until(self.at(c, "ግሉኮስ"))
        glu = [hexa(0.15).move_to(vc + np.array([1.9 + 0.5 * (i % 3), 1.1 + 0.55 * (i // 3), 0])).set_z_index(8)
               for i in range(6)]
        self.play(LaggedStart(*[FadeIn(g, scale=0.5) for g in glu], lag_ratio=0.1), run_time=0.4)
        ci = 2.3 / 2 * 0.62
        ys = [1.0, 0.6, 0.2, -0.2, 0.4, 0.8]
        self.play(LaggedStart(*[g.animate.move_to(vc + np.array([ci, y, 0])) for g, y in zip(glu, ys)], lag_ratio=0.1),
                  run_time=0.8)
        self.play(LaggedStart(*[g.animate.move_to(vc + np.array([ci, -2.5, 0])).set_opacity(0.2) for g in glu],
                              lag_ratio=0.08), run_time=0.8)
        self.remove(*glu)
        row = VGroup(hexa(0.16), lat("glucose", 26, color=C_SUG, weight=BOLD), lat("→", 28, color=INK),
                     Line(LEFT * 0.3, RIGHT * 0.3, stroke_color=C_BLOOD, stroke_width=8),
                     lat("blood", 26, color=C_BLOOD, weight=BOLD), check_mark(r=0.17)).arrange(RIGHT, buff=0.16)
        row.move_to([self.leg_x + row.width / 2, 1.6, 0])
        self.sfx("ding", -14)
        self.play(FadeIn(row, shift=LEFT * 0.2), run_time=max(0.3, min(0.5, c.left(0.6))))
        self.leg = VGroup(row)
        self.wait(max(FPS, c.left(0.5)))

    def beat_lacteal(self, c):
        V = self.vil
        vc = V.get_center()
        lt_top = V.lact_ref.get_top()
        fa = []
        for i in range(5):
            m = (fatty_acid(0.8) if i % 2 == 0 else glycerol(0.7)).move_to(vc + np.array([1.7 + 0.45 * (i % 3),
                                                                                          2.0 + 0.4 * (i // 3), 0]))
            fa.append(m.set_z_index(8))
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in fa], lag_ratio=0.1), run_time=0.4)
        c.until(self.at(c, "ላክቲያል") - 0.4)
        self.play(LaggedStart(*[m.animate.move_to(lt_top + DOWN * (0.15 + 0.32 * i)) for i, m in enumerate(fa)],
                              lag_ratio=0.1), run_time=0.8)
        self.play(LaggedStart(*[m.animate.move_to(V.lact_ref.get_bottom() + UP * 0.1).set_opacity(0.2) for m in fa],
                              lag_ratio=0.08), V[2].animate.set_fill("#FDE68A"), run_time=0.7)
        self.remove(*fa)
        row = VGroup(fatty_acid(0.8), glycerol(0.7), lat("fatty acids + glycerol", 24, color=C_FAT, weight=BOLD),
                     lat("→", 28, color=INK), lat("lacteal", 26, color=C_LACT, weight=BOLD), check_mark(r=0.17)
                     ).arrange(RIGHT, buff=0.14)
        row.move_to([self.leg_x + row.width / 2, 0.55, 0])
        self.sfx("ding", -14)
        self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.4)
        # starch is too big: it bounces off the wall
        c.until(self.at(c, "ስታርች"))
        stc = hex_chain(7, 0.14).move_to(vc + np.array([2.6, -0.4, 0])).set_z_index(8)
        self.play(FadeIn(stc, shift=LEFT * 0.3), run_time=0.3)
        wall_x = vc[0] + 2.3 / 2 + 0.12
        self.play(stc.animate.move_to([wall_x + stc.width / 2, vc[1] - 0.4, 0]), run_time=0.35)
        bad = x_mark(r=0.2).move_to([wall_x + 0.2, vc[1] + 0.05, 0]).set_z_index(10)
        self.sfx("pop", -8)
        self.play(stc.animate.shift(RIGHT * 0.8), FadeIn(bad, scale=0.4), Wiggle(stc), run_time=0.5)
        r3 = VGroup(hex_chain(3, 0.12), lat("starch", 26, color=C_SUG, weight=BOLD),
                    am("ሳይፈጭ አይመጠጥም", 22, color=INK), x_mark(r=0.17)).arrange(RIGHT, buff=0.16)
        r3.move_to([self.leg_x + r3.width / 2, -0.55, 0])
        self.play(FadeIn(r3, shift=LEFT * 0.2), run_time=max(0.25, min(0.45, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ large intestine + kidney (YouTube)
    def beat_colon(self, c):
        self.clear(c.t(0.05))
        g = self.build_map()
        self.play(FadeIn(g), FadeIn(self.lab_si), FadeIn(self.lab_li), run_time=min(0.6, c.t(0.08)))
        c.until(self.at(c, "ውሃን"))
        self.play(g.li[1].animate.set_stroke(C_WATER, width=g.li[1].get_stroke_width() + 2), Indicate(self.lab_li[2], color=C_WATER),
                  run_time=0.5)
        cen = g.get_center()
        wd = []
        for k, t in enumerate(np.linspace(0.06, 0.86, 9)):
            p = g.li[1].point_from_proportion(t)
            d = p - cen
            d = d / (np.linalg.norm(d) + 1e-6)
            wd.append((water_drop(0.1).move_to(p).set_z_index(9), p + d * 0.75))
        self.play(LaggedStart(*[FadeIn(w, scale=0.4) for w, _ in wd], lag_ratio=0.06), run_time=0.4)
        self.play(LaggedStart(*[w.animate.move_to(e).set_opacity(0.25) for w, e in wd], lag_ratio=0.06), run_time=0.9)
        wt = chip([water_drop(0.12), lat("water reabsorption", 22, color=C_WATER, weight=BOLD)], C_WATER)
        wt.next_to(self.lab_li[2], RIGHT, buff=0.3)
        self.play(FadeIn(wt, shift=LEFT * 0.2), run_time=0.35)
        c.until(self.at(c, "ዩሪያን") - 0.2)
        kd = kidney(1.3).move_to([3.4, 0.6, 0])
        kl = VGroup(lat("kidney", 32, color="#FCA5A5", weight=BOLD), am("ኩላሊት", 24, color=DIM)).arrange(DOWN, buff=0.06)
        kl.next_to(kd, LEFT, buff=0.4)
        self.sfx("pop", -12)
        self.play(FadeIn(kd, scale=0.7), FadeIn(kl), run_time=0.45)
        urea = [Dot(kd.get_center() + np.array([0.1 * (i - 2), 0.15 * (i % 2), 0]), radius=0.06, color="#FDE68A").set_z_index(9)
                for i in range(5)]
        ul = VGroup(lat("urea", 28, color="#FDE68A", weight=BOLD), lat("→ urine", 26, color=INK)).arrange(RIGHT, buff=0.12)
        ul.move_to(kd.get_bottom() + DOWN * 1.35 + RIGHT * 0.6)
        c.until(self.at(c, "ኩላሊት"))
        self.play(LaggedStart(*[d.animate.move_to(kd[0].get_end() + DOWN * 0.15) for d in urea], lag_ratio=0.1),
                  FadeIn(ul, shift=DOWN * 0.2), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ exam tip (YouTube)
    def beat_tip(self, c):
        s = L["body"] - 4
        en = chomper(0.24, "#94A3B8")
        r1 = VGroup(bile_drop(0.22), lat("bile", s, color=C_BILE, weight=BOLD), am("= ኢንዛይም አይደለም", s - 2, color=INK),
                    VGroup(en, no_sign(en, w=5))).arrange(RIGHT, buff=0.22)
        r1b = VGroup(fat_drop(0.3), lat("→", s, color=INK),
                     VGroup(*[fat_drop(0.12, coat=C_BILE) for _ in range(6)]).arrange_in_grid(2, 3, buff=0.06),
                     am("ስብን ይበትናል", s - 2, color=INK)).arrange(RIGHT, buff=0.22)
        r2 = VGroup(chomper(0.24), lat("lipase", s, color=C_LIPASE, weight=BOLD), am("ይፈጫል →", s - 2, color=INK),
                    lat("fatty acids + glycerol", s - 4, color=C_FAT, weight=BOLD)).arrange(RIGHT, buff=0.22)
        g = self.card("የፈተና ምክር", [r1, r1b, r2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ቢል"))
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ስብን"))
        self.play(FadeIn(r1b, shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ፍጨቱን"))
        self.sfx("pop", -12)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(r2[1], color=C_LIPASE), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"A": [flask(0.32), am("HCl → stomach (ጨጓራ)", s, color=C_ACID, weight=BOLD)],
            "C": [kidney(0.32), am("urea → kidney (ኩላሊት)", s, color="#FCA5A5", weight=BOLD)],
            "D": [hexa(0.12), am("glucose → blood capillary", s, color=C_BLOOD, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("small intestine",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            c.until(self.at(c, "ትንሹ"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.15), run_time=0.6)
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("map") as c:
            self.beat_map(c)
        with self.cue("stomach") as c:
            self.beat_stomach(c)
        with self.cue("protease") as c:
            self.beat_protease(c)
        with self.cue("bile") as c:
            self.beat_bile(c)
        with self.cue("emulsify") as c:
            self.beat_emulsify(c)
        with self.cue("area") as c:
            self.beat_area(c)
        with self.cue("lipase") as c:
            self.beat_lipase(c)
        with self.cue("villus") as c:
            self.beat_villus(c)
        with self.cue("lacteal") as c:
            self.beat_lacteal(c)
        with self.cue("colon") as c:
            self.beat_colon(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["bile → fat ይበትናል",
                                "surface area ይጨምራል (×2, ×4)",
                                "lipase → በፍጥነት ይፈጫል"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "Digestion in the mouth · የምራቅ ሙከራ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("intestine",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.15), run_time=c.left(0.6))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bile") as c:
            self.beat_emulsify(c, tt=True)
        with self.cue("area") as c:
            self.beat_area(c)
        with self.cue("tt_lipase") as c:
            self.beat_lipase(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
