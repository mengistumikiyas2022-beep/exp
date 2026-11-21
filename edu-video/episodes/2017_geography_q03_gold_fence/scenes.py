"""2017 E.C. Geography · Question 3 — conflict over UNEQUAL ACCESS to a gold mine = structural-induced scarcity (C).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows — ONE gold "pie" and a crowd, three ways the share per person can fall:
    * SUPPLY  (orange): the mine runs low, the pie itself shrinks 100 → 50 kg; 10 people → 5 kg each
    * DEMAND  (blue):   the pie stays 100 kg, the crowd grows 10 → 20 (population growth is one cause of this)
                        → 5 kg each. Option A (population growth-induced) is a kind of demand-induced scarcity.
    * STRUCTURAL (pink): pie 100 kg, people 10 — nothing changed — but a fence goes up: 2 people hold 80 kg
                        (40 kg each), the other 8 share 20 kg (2.5 kg each) → sparks of conflict.
Live readouts: pie size (kg), number of people, share per person for the majority (+ a bar), and the share of
the few. The question's key words "unequal access" light up in pink and an arrow ties them to the fence.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_CROWD, C_DEMAND, C_GOLD, C_STRUCT, C_SUPPLY, bolt, fence, nuggets,  # noqa: E402
                        opt_icon, person, pie_shape)

Q = json.loads((HERE / "script.json").read_text())["question"]

C_ANGRY = "#F87171"
START = 0.8 * PI                     # wedges run clockwise from here; the crumbs end up centred on the left (π)
BASE = [0.1, 0.0] * 10               # 20 slots: 10 people, the odd slots are room for newcomers
DEM = [0.05] * 20
STRC = [0.4, 0.0, 0.4, 0.0] + [0.025, 0.0] * 8

if PORTRAIT:
    LAB = dict(c=(-0.3, 2.7), R=1.1, ring=1.75, ps=0.72, dr=0.5)
    HOOK = dict(c=(-0.3, 1.7), R=1.15, ring=1.8, ps=0.75, dr=0.52)
    P = dict(chip=np.array([-0.3, 5.05, 0]), lx=-3.3, vx=1.15, rows=[0.3, -0.35, -1.0], bar_y=-1.42, row4=-1.95,
             bar_w=6.1, lbl=24, val=34)
else:
    LAB = dict(c=(-3.3, 0.35), R=1.4, ring=2.2, ps=0.9, dr=0.65)
    HOOK = dict(c=(0.0, -0.4), R=1.3, ring=2.05, ps=0.85, dr=0.55)
    P = dict(chip=np.array([3.7, 3.2, 0]), lx=1.1, vx=4.75, rows=[2.0, 1.1, 0.2], bar_y=-0.32, row4=-1.15,
             bar_w=5.3, lbl=28, val=40)


def polar(c, a, r):
    return np.array([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0])


class Lab:
    """the gold pie + the people around it, driven by trackers (pie size, wedge shares)."""

    def __init__(self, g):
        self.C, self.R, self.ring, self.ps, self.dr = np.array([*g["c"], 0]), g["R"], g["ring"], g["ps"], g["dr"]
        self.size = ValueTracker(100)
        self.mix = ValueTracker(1)
        self.a = np.array(BASE)
        self.b = np.array(BASE)
        self.wedges = always_redraw(self._draw)
        self.people = VGroup(*[person(C_CROWD, self.ps).move_to(self.spot(START - (i + 0.5) * TAU / 10))
                               for i in range(10)]).set_z_index(5)
        self.extra = VGroup(*[person(C_DEMAND, self.ps).move_to(self.spot(START - (2 * j + 1.5) * TAU / 20))
                              for j in range(10)]).set_z_index(5)

    def spot(self, a, dr=0.0):
        return polar(self.C, a, self.ring + dr)

    def shares(self):
        m = self.mix.get_value()
        return (1 - m) * self.a + m * self.b

    def _draw(self):
        r = self.R * np.sqrt(max(self.size.get_value(), 1) / 100)
        return VGroup(pie_shape(r, self.shares(), START), nuggets(r)).shift(self.C)

    def to(self, target):
        """returns the animation that moves the wedges to `target` shares."""
        self.a = self.shares()
        self.b = np.array(target)
        self.mix.set_value(0)
        return self.mix.animate.set_value(1)

    def fences(self):
        out = self.ring + self.dr + 0.35
        return VGroup(*[fence(self.C, polar(self.C, a, out), post=0.3 if not PORTRAIT else 0.26,
                              w=8 if not PORTRAIT else 6) for a in (START, START + 0.4 * PI)]).set_z_index(4)

    def grab(self):
        """animations for the structural split: 2 people (1, 6) become the crowned few; 8 move into the crumbs."""
        anims = []
        elite = {1: 0.4 * PI, 6: -0.4 * PI}
        crowd = {9: (0.953, 0), 0: (0.86, 0), 2: (0.948, 1), 3: (0.845, 1),      # go round over the top
                 8: (-0.953, 0), 7: (-0.86, 0), 5: (-0.948, 1), 4: (-0.845, 1)}  # go round underneath
        for i, a1 in elite.items():
            p = self.people[i]
            new = person(C_STRUCT, self.ps, crown=True).move_to(self.spot(a1)).set_z_index(5)
            anims.append(Transform(p, new))
        for i, (a1, row) in crowd.items():
            p = self.people[i]
            a0 = START - (i + 0.5) * TAU / 10
            if i == 9:
                a0 += TAU            # -1.1π → 0.9π: travel the short way
            a1 = a1 * PI
            r1 = 0.1 + row * self.dr

            def upd(m, alpha, a0=a0, a1=a1, r1=r1):
                s = smooth(alpha)
                m.move_to(self.spot(a0 + (a1 - a0) * s, r1 * s + 0.35 * np.sin(PI * s)))
            anims.append(UpdateFromAlphaFunc(p, upd))
        return anims

    def crowd(self):
        return VGroup(*[self.people[i] for i in (0, 2, 3, 4, 5, 7, 8, 9)])

    def elite(self):
        return VGroup(self.people[1], self.people[6])


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: nothing changed, yet they fight
    def beat_hook(self, c):
        lab = Lab(HOOK)
        title = am("ለምን ተጣሉ?", L["title"] - 4, weight=BOLD, color=INK)
        title.move_to(L["cx"] * RIGHT + UP * (4.6 if PORTRAIT else 3.35))
        self.add(lab.wedges)
        self.sfx("whoosh", -8)
        self.play(FadeIn(lab.wedges, scale=0.6), LaggedStart(*[FadeIn(p, scale=0.5) for p in lab.people],
                                                             lag_ratio=0.08), run_time=c.t(0.12))
        ok1 = VGroup(am("ወርቅ", 30, color=C_GOLD, weight=BOLD), check_mark(r=0.16)).arrange(RIGHT, buff=0.12)
        ok2 = VGroup(am("ሰው", 30, color=C_CROWD, weight=BOLD), check_mark(r=0.16)).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            VGroup(ok1, ok2).arrange(RIGHT, buff=0.8).move_to(L["cx"] * RIGHT + UP * (lab.C[1] - lab.ring - 0.85))
        else:
            ok1.move_to(lab.C + RIGHT * 3.6 + UP * 0.5)
            ok2.next_to(ok1, DOWN, buff=0.4, aligned_edge=LEFT)
        c.until(self.at(c, "ወርቁ"))
        self.sfx("pop", -10)
        self.play(FadeIn(ok1, shift=LEFT * 0.2), Indicate(lab.wedges, color=C_GOLD, scale_factor=1.05),
                  run_time=c.t(0.1))
        c.until(self.at(c, "ሰውም"))
        self.sfx("pop", -10)
        self.play(FadeIn(ok2, shift=LEFT * 0.2), Indicate(lab.people, color=WHITE, scale_factor=1.08),
                  run_time=c.t(0.1))
        c.until(self.at(c, "ታዲያ"))
        fz = lab.fences()
        self.sfx("whoosh", -6)
        self.play(*[Create(f) for f in fz], run_time=c.t(0.08))
        self.play(lab.to(STRC), *lab.grab(), run_time=c.t(0.13))
        sparks = self.sparks(lab, fz)
        self.sfx("wrong", -10)
        self.play(FadeIn(title, shift=DOWN * 0.3), LaggedStart(*[FadeIn(b, scale=0.3) for b in sparks], lag_ratio=0.2),
                  lab.crowd().animate.set_color(C_ANGRY), run_time=c.t(0.1))
        self.play(Wiggle(title), Wiggle(sparks), run_time=max(1 / 30, c.left(0.6)))
        lab.wedges.clear_updaters()
        self.hook = VGroup(title, ok1, ok2, fz, sparks, lab.wedges, lab.people)

    def sparks(self, lab, fz):
        s = 0.55 if PORTRAIT else 0.7
        pts = [polar(lab.C, START - 0.17, lab.ring + 0.35), polar(lab.C, START + 0.4 * PI + 0.17, lab.ring + 0.35),
               polar(lab.C, PI, lab.ring + lab.dr + 0.75)]
        return VGroup(*[bolt(s).move_to(p).rotate(0.3 * (k - 1)) for k, p in enumerate(pts)]).set_z_index(8)

    # ------------------------------------------------------------------ question card
    def row_icon(self, i):
        row = self.opts[i]
        ic = opt_icon("ABCD"[i], 1).scale_to_fit_height(row[0].height * 0.55)
        if ic.width > (0.8 if PORTRAIT else 1.2):
            ic.scale_to_fit_width(0.8 if PORTRAIT else 1.2)
        return ic.next_to(row[2], RIGHT, buff=0.3)

    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            if not PORTRAIT:
                row.add(self.row_icon(i))
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_SUPPLY, width=5), D[2].animate.set_color(C_SUPPLY), run_time=c.t(0.1))
        s = 22 if PORTRAIT else 24
        chip1 = self.row_chip(3, [am("ወርቅ ጥቂት ነው", s, color=C_SUPPLY, weight=BOLD),
                                  MathTex(r"\Rightarrow", font_size=36, color=INK),
                                  lat("Supply?", s, color=C_SUPPLY, weight=BOLD)], color=C_SUPPLY, cover=0.5)
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(3, [am("ወርቁ ቀንሷል", s, color=INK, weight=BOLD),
                                  lat("?", s + 8, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.5)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.12))
        self.play(Wiggle(chip2), Indicate(self.q_hl, color=C_STRUCT, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        D = self.opts[3]
        D[0].set_stroke(DIM, width=2.5)
        D[2].set_color(INK)
        self.q_hl.set_color(C_BAD)

    # ------------------------------------------------------------------ the lab: pie, people, readouts
    def build_lab(self):
        self.lab = Lab(LAB)
        self.people_n = ValueTracker(10)
        self.share = ValueTracker(10)
        self.few = ValueTracker(10)
        rows = VGroup()
        specs = (("የወርቁ መጠን", self.lab.size, "kg", 0, C_GOLD), ("የሰዎች ብዛት", self.people_n, "", 0, C_CROWD),
                 ("ለአብዛኛው ሰው ድርሻ", self.share, "kg", 1, INK))
        for (txt, tr, unit, dec, col), y in zip(specs, P["rows"]):
            lbl = am(txt, P["lbl"], color=DIM).move_to([P["lx"], y, 0], aligned_edge=LEFT)
            val = self.readout("", tr, unit, decimals=dec, color=col, size=P["val"])
            val.move_to([P["vx"], y, 0], aligned_edge=LEFT)
            rows.add(VGroup(lbl, val))
        self.ro_rows = rows
        x0, W, h = P["lx"], P["bar_w"], 0.2
        self.bar_col = INK
        self.bar_track = RoundedRectangle(corner_radius=h / 2, width=W, height=h, fill_color="#232A38", fill_opacity=1,
                                          stroke_color="#3B4252", stroke_width=2).move_to([x0 + W / 2, P["bar_y"], 0])

        def mk_bar():
            w = max(0.03, W * self.share.get_value() / 10)
            return RoundedRectangle(corner_radius=min(h * 0.4, w / 2), width=w, height=h * 0.75,
                                    fill_color=self.bar_col, fill_opacity=1, stroke_width=0
                                    ).move_to([x0 + w / 2, P["bar_y"], 0]).set_z_index(3)
        self.bar = always_redraw(mk_bar)
        lbl4 = am("ለጥቂቶቹ (ለእያንዳንዱ)", P["lbl"], color=C_STRUCT).move_to([P["lx"], P["row4"], 0], aligned_edge=LEFT)
        val4 = self.readout("", self.few, "kg", decimals=0, color=C_STRUCT, size=P["val"])
        val4.move_to([P["vx"], P["row4"], 0], aligned_edge=LEFT)
        self.row4 = VGroup(lbl4, val4)
        self.chip = None

    def head_chip(self, num, en, amh, color):
        disc = Circle(radius=0.26, fill_color=color, fill_opacity=1, stroke_width=0)
        n = lat(str(num), 24, color=BG, weight=BOLD).move_to(disc)
        t = VGroup(lat(en, 30 if PORTRAIT else 32, color=color, weight=BOLD),
                   am("· " + amh, 28 if PORTRAIT else 30, color=color, weight=BOLD)).arrange(RIGHT, buff=0.15)
        g = VGroup(VGroup(disc, n), t).arrange(RIGHT, buff=0.22).move_to(P["chip"])
        return fit(g, 6.3 if PORTRAIT else 5.9)

    def swap_chip(self, chip, rt):
        anims = [FadeIn(chip, shift=DOWN * 0.2)]
        if self.chip is not None:
            anims.append(FadeOut(self.chip, shift=UP * 0.2))
        self.play(*anims, run_time=rt)
        if self.chip is not None:
            self.remove(self.chip)
        self.chip = chip

    def beat_pie(self, c):
        self.build_lab()
        lab = self.lab
        self.add(lab.wedges)
        self.sfx("whoosh", -10)
        self.play(FadeIn(lab.wedges, scale=0.5), run_time=c.t(0.1))
        c.until(self.at(c, "መቶ"))
        self.play(FadeIn(self.ro_rows[0]), Indicate(lab.wedges, color=C_GOLD, scale_factor=1.06), run_time=c.t(0.1))
        c.until(self.at(c, "አስር ሰዎች"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in lab.people], lag_ratio=0.1), FadeIn(self.ro_rows[1]),
                  run_time=c.t(0.14))
        c.until(self.at(c, "ለእያንዳንዱ"))
        self.add(self.bar)
        self.play(FadeIn(self.ro_rows[2]), FadeIn(self.bar_track), run_time=c.t(0.08))
        self.play(Indicate(self.ro_rows[2][0], color=C_GOOD, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    def beat_supply(self, c, quick=False):
        lab = self.lab
        self.bar_col = C_SUPPLY
        if not quick:
            self.swap_chip(self.head_chip(1, "Supply-induced", "አቅርቦት", C_SUPPLY), c.t(0.08))
        mk = "ኬኩ ራሱ" if not quick else "ኬኩ"
        c.until(self.at(c, mk))
        self.sfx("whoosh", -10)
        self.play(lab.size.animate.set_value(50), self.share.animate.set_value(5),
                  Indicate(self.ro_rows[0][0], color=C_SUPPLY, scale_factor=1.15),
                  run_time=c.t(0.22 if not quick else 0.2), rate_func=smooth)
        arrow = Arrow(polar(lab.C, PI / 4, lab.R * 1.05), polar(lab.C, PI / 4, lab.R * 0.72), buff=0, color=C_SUPPLY,
                      stroke_width=7, max_tip_length_to_length_ratio=0.4).set_z_index(6)
        self.play(GrowArrow(arrow), Indicate(self.ro_rows[2][0], color=C_SUPPLY, scale_factor=1.2), run_time=0.5)
        self.play(Circumscribe(self.ro_rows[2], color=self.bar_col, buff=0.12), run_time=max(1 / 30, c.left(0.7 if not quick else 0.4)))
        self.supply_arrow = arrow

    def regrow(self, rt):
        """back to the start: 100 kg, 10 people, 10 kg each."""
        self.drop(getattr(self, "supply_arrow", None), rt=0)
        self.play(self.lab.size.animate.set_value(100), self.share.animate.set_value(10), run_time=rt)

    def beat_demand(self, c, quick=False):
        lab = self.lab
        if not quick:
            self.swap_chip(self.head_chip(2, "Demand-induced", "ፍላጎት", C_DEMAND), c.t(0.08))
        self.regrow(c.t(0.07))
        self.bar_col = C_DEMAND
        c.until(self.at(c, "ሰዎች"))
        moves = [p.animate.move_to(lab.spot(START - (2 * i + 0.5) * TAU / 20)) for i, p in enumerate(lab.people)]
        self.sfx("pop", -10)
        self.play(lab.to(DEM), *moves, LaggedStart(*[FadeIn(p, scale=0.3) for p in lab.extra], lag_ratio=0.08),
                  self.people_n.animate.set_value(20), self.share.animate.set_value(5),
                  run_time=c.t(0.24 if not quick else 0.2))
        self.play(Indicate(self.ro_rows[1][0], color=C_DEMAND, scale_factor=1.2),
                  Indicate(self.ro_rows[2][0], color=C_DEMAND, scale_factor=1.2), run_time=0.5)
        mk = "በሕዝብ" if not quick else "የሕዝብ"
        c.until(self.at(c, mk))
        fam = self.family_tag()
        self.sfx("pop", -10)
        self.play(FadeIn(fam, scale=0.8), run_time=c.t(0.1))
        self.play(Indicate(fam[1], color=C_DEMAND, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        self.fam = fam

    def family_tag(self):
        """A (population growth) sits inside B (demand): same family."""
        s = 22 if PORTRAIT else 24
        a = VGroup(lat("A", s + 2, color=C_ACCENT, weight=BOLD), lat("Population growth", s, color=INK))
        a.arrange(RIGHT, buff=0.15)
        inner = SurroundingRectangle(a, buff=0.1, corner_radius=0.1, color=C_DEMAND, stroke_width=2)
        b = VGroup(lat("B", s + 2, color=C_ACCENT, weight=BOLD), lat("Demand-induced", s, color=C_DEMAND, weight=BOLD))
        b.arrange(RIGHT, buff=0.15)
        body = VGroup(b, VGroup(a, inner)).arrange(DOWN, buff=0.14)
        outer = SurroundingRectangle(body, buff=0.14, corner_radius=0.14, color=C_DEMAND, stroke_width=3,
                                     fill_color=BG, fill_opacity=0.95)
        g = VGroup(outer, body).set_z_index(9)
        if PORTRAIT:
            g.move_to([L["cx"], P["row4"], 0])
        else:
            g.move_to([P["chip"][0], P["row4"], 0])
        return g

    def unshrink_crowd(self, rt):
        """back to 10 people before the structural case."""
        lab = self.lab
        moves = [p.animate.move_to(lab.spot(START - (i + 0.5) * TAU / 10)) for i, p in enumerate(lab.people)]
        self.play(lab.to(BASE), *moves, *[FadeOut(p, scale=0.4) for p in lab.extra],
                  self.people_n.animate.set_value(10), self.share.animate.set_value(10), run_time=rt)
        self.remove(*lab.extra)

    def beat_structural(self, c, quick=False):
        lab = self.lab
        if not quick:
            self.swap_chip(self.head_chip(3, "Structural-induced", "መዋቅራዊ", C_STRUCT), c.t(0.08))
        self.drop(getattr(self, "fam", None), rt=0.25)
        self.unshrink_crowd(c.t(0.08))
        same = VGroup(check_mark(r=0.13).next_to(self.ro_rows[0][1], RIGHT, buff=0.2),
                      check_mark(r=0.13).next_to(self.ro_rows[1][1], RIGHT, buff=0.2))
        if PORTRAIT:
            for m, r in zip(same, self.ro_rows[:2]):
                m.next_to(r[1], RIGHT, buff=0.15)
        c.until(self.at(c, "ኬኩም"))
        self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in same], lag_ratio=0.4), run_time=c.t(0.1))
        self.same = same
        c.until(self.at(c, "አጥር"))
        fz = lab.fences()
        self.sfx("whoosh", -6)
        self.play(*[Create(f) for f in fz], run_time=c.t(0.1))
        self.fz = fz
        c.until(self.at(c, "ሁለት"))
        self.bar_col = C_STRUCT
        self.play(lab.to(STRC), *lab.grab(), self.share.animate.set_value(2.5), self.few.animate.set_value(40),
                  FadeIn(self.row4), run_time=c.t(0.22 if not quick else 0.2))
        self.play(Indicate(self.row4[0], color=C_STRUCT, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    def beat_conflict(self, c):
        lab = self.lab
        brace_tgt = self.ro_rows[2][0]
        self.play(Indicate(lab.crowd(), color=C_ANGRY, scale_factor=1.1), run_time=c.t(0.12))
        c.until(self.at(c, "ሁለት ኪሎ"))
        self.sfx("wrong", -10)
        self.play(Indicate(brace_tgt, color=C_BAD, scale_factor=1.3), Circumscribe(self.ro_rows[2], color=self.bar_col, buff=0.12), run_time=c.t(0.14))
        c.until(self.at(c, "ኢፍትሐዊ"))
        sparks = self.sparks(lab, self.fz)
        self.sfx("pop", -6)
        self.play(LaggedStart(*[FadeIn(b, scale=0.3) for b in sparks], lag_ratio=0.25),
                  lab.crowd().animate.set_color(C_ANGRY), run_time=c.t(0.14))
        boom = am("ግጭት!", 40 if PORTRAIT else 46, color=C_BAD, weight=BOLD)
        boom.move_to(lab.C + LEFT * 1.9 + UP * 2.55)
        if PORTRAIT:
            boom.move_to(polar(lab.C, 0.5 * PI, 0) + RIGHT * 1.9 + UP * 1.75)
        self.play(FadeIn(boom, scale=1.6), Wiggle(sparks), run_time=c.t(0.1))
        self.play(Wiggle(lab.crowd()), Wiggle(boom), run_time=max(1 / 30, c.left(0.7)))
        self.sparks_g, self.boom = sparks, boom

    def beat_match(self, c, stem_only=False):
        """the question's key words light up and point at the fence."""
        lab = self.lab
        old = [self.ro_rows, self.bar, self.bar_track, self.row4, getattr(self, "same", None)]
        stem = wrap(Q["stem"], 5.9 if PORTRAIT else 5.7, 26 if PORTRAIT else 28, weight=BOLD)
        hl = VGroup()
        for line in stem:
            for w in ("unequal", "access"):
                g = find_word(line, w)
                if g is not None:
                    hl.add(g)
        if PORTRAIT:
            stem.move_to([L["cx"], -0.75, 0])
        else:
            stem.move_to([3.85, 0.4, 0])
        box = SurroundingRectangle(stem, buff=0.25, corner_radius=0.15, color=DIM, stroke_width=2, fill_color=C_CARD,
                                   fill_opacity=1)
        self.drop(*[m for m in old if m is not None], rt=c.t(0.08))
        self.play(FadeIn(box), FadeIn(stem), run_time=c.t(0.12))
        c.until(self.at(c, "እኩል"))
        ul = VGroup(*[Underline(h, color=C_STRUCT, stroke_width=5, buff=0.06) for h in hl])
        self.sfx("pop", -8)
        self.play(hl.animate.set_color(C_STRUCT), Create(ul), run_time=c.t(0.14))
        c.until(self.at(c, "ይኸው"))
        tip = polar(lab.C, START + 0.2 * PI, lab.ring + lab.dr + 0.1)
        src = hl[0].get_left() + LEFT * 0.1 if not PORTRAIT else hl[0].get_top() + UP * 0.1
        arr = CurvedArrow(src, tip, angle=-0.6 if not PORTRAIT else 0.5, color=C_STRUCT, stroke_width=6)
        arr.set_z_index(9)
        self.sfx("whoosh", -8)
        self.play(Create(arr), run_time=c.t(0.14))
        self.play(*[Indicate(f, color=C_ACC, scale_factor=1.08) for f in self.fz], Flash(tip, color=C_STRUCT),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok: supply + demand in one cue
    def beat_tt_types(self, c):
        self.build_lab()
        lab = self.lab
        self.add(lab.wedges, self.bar)
        self.play(FadeIn(lab.wedges), LaggedStart(*[FadeIn(p, scale=0.4) for p in lab.people], lag_ratio=0.05),
                  FadeIn(self.ro_rows), FadeIn(self.bar_track), run_time=c.t(0.08))
        self.bar_col = C_SUPPLY
        c.until(self.at(c, "ኬኩ"))
        arrow = Arrow(polar(lab.C, PI / 4, lab.R * 1.05), polar(lab.C, PI / 4, lab.R * 0.72), buff=0, color=C_SUPPLY,
                      stroke_width=7, max_tip_length_to_length_ratio=0.4).set_z_index(6)
        self.sfx("whoosh", -10)
        self.play(lab.size.animate.set_value(50), self.share.animate.set_value(5), GrowArrow(arrow),
                  run_time=c.t(0.14))
        self.supply_arrow = arrow
        c.until(self.at(c, "ፍላጎት"))
        self.regrow(0.4)
        self.bar_col = C_DEMAND
        c.until(self.at(c, "ሰዎች"))
        moves = [p.animate.move_to(lab.spot(START - (2 * i + 0.5) * TAU / 20)) for i, p in enumerate(lab.people)]
        self.sfx("pop", -10)
        self.play(lab.to(DEM), *moves, LaggedStart(*[FadeIn(p, scale=0.3) for p in lab.extra], lag_ratio=0.06),
                  self.people_n.animate.set_value(20), self.share.animate.set_value(5), run_time=c.t(0.14))
        c.until(self.at(c, "የሕዝብ"))
        fam = self.family_tag()
        self.sfx("pop", -10)
        self.play(FadeIn(fam, scale=0.8), run_time=c.t(0.08))
        self.play(Indicate(fam[1], color=C_DEMAND, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        self.fam = fam

    # ------------------------------------------------------------------ TikTok: fence + key words in one cue
    def beat_tt_fence(self, c):
        lab = self.lab
        self.drop(getattr(self, "fam", None), rt=0.2)
        self.unshrink_crowd(c.t(0.07))
        same = VGroup(check_mark(r=0.13).next_to(self.ro_rows[0][1], RIGHT, buff=0.15),
                      check_mark(r=0.13).next_to(self.ro_rows[1][1], RIGHT, buff=0.15))
        c.until(self.at(c, "ኬኩም"))
        self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in same], lag_ratio=0.4), run_time=c.t(0.08))
        c.until(self.at(c, "አጥር"))
        fz = lab.fences()
        self.fz = fz
        self.sfx("whoosh", -6)
        self.play(*[Create(f) for f in fz], run_time=c.t(0.07))
        self.bar_col = C_STRUCT
        self.play(lab.to(STRC), *lab.grab(), self.share.animate.set_value(2.5), self.few.animate.set_value(40),
                  FadeIn(self.row4), run_time=c.t(0.17))
        key = VGroup(lat("unequal access", 34, color=C_STRUCT, weight=BOLD))
        ul = Underline(key[0], color=C_STRUCT, stroke_width=5)
        key.add(ul)
        key.move_to(P["chip"])
        self.sfx("pop", -8)
        self.play(FadeIn(key, scale=1.3), run_time=c.t(0.06))
        c.until(self.at(c, "ይኸው"))
        sparks = self.sparks(lab, fz)
        self.sfx("wrong", -10)
        self.play(LaggedStart(*[FadeIn(b, scale=0.3) for b in sparks], lag_ratio=0.2),
                  lab.crowd().animate.set_color(C_ANGRY), run_time=c.t(0.1))
        self.play(Wiggle(sparks), Indicate(key, color=C_ACC), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = lat("unequal access · unequal distribution", 32 if not PORTRAIT else 28, color=C_STRUCT, weight=BOLD)
        l2 = am("ወይም ጥቂቶች ሀብቱን ሲቆጣጠሩ", 32, color=INK)
        l3 = VGroup(MathTex(r"\Rightarrow", font_size=56, color=INK),
                    lat("Structural-induced scarcity", 36 if not PORTRAIT else 30, color=C_STRUCT, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [l1, l2, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "እኩል"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ወይም"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "መልሱ"))
        self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[3], color=C_STRUCT, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}
WHY = {"A": "ሕዝቡ አልጨመረም", "B": "ፍላጎቱ አልጨመረም", "D": "ወርቁ አልቀነሰም"}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("unequal", "access"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "በወርቅ"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "እኩል"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("pie") as c:
            self.clear(c.t(0.06))
            self.beat_pie(c)
        with self.cue("supply") as c:
            self.beat_supply(c)
        with self.cue("demand") as c:
            self.beat_demand(c)
        with self.cue("structural") as c:
            self.beat_structural(c)
        with self.cue("conflict") as c:
            self.beat_conflict(c)
        with self.cue("match") as c:
            self.beat_match(c)
        with self.cue("answer") as c:
            self.lab.wedges.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Supply → ኬኩ ያንሳል",
                                "Demand → ሰው ይበዛል (A ⊂ B)",
                                "Structural → ጥቂቶች ይይዛሉ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "የተፈጥሮ ሀብት good governance")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("unequal", "access"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            c.until(self.at(c, "እኩል"))
            self.play(Indicate(self.q_hl, color=C_STRUCT, scale_factor=1.15), run_time=c.t(0.1))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.8)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_types") as c:
            self.clear(0.3)
            self.beat_tt_types(c)
        with self.cue("tt_fence") as c:
            self.beat_tt_fence(c)
        with self.cue("answer") as c:
            self.lab.wedges.clear_updaters()
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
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
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
