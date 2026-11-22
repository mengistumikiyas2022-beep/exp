"""2017 E.C. Geography · Question 5 — indigenous conflict resolution works through compensation + reconciliation (D).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * HOOK: two villages with a red revenge loop spinning faster and faster between them; a gavel (punishment) on one
      side and a handshake (reconciliation) on the other, both drawn in the same neutral white — "punishment, or
      reconciliation?"
    * THE CYCLE: a harm, then revenge, then counter-revenge: red blows fly between the families, the revenge counter
      climbs, the peace meter drains, the loop spins up.
    * PUNISHMENT ONLY (A/B/C's logic): a court bench and gavel halt the loop for a moment; one side "wins", the other
      "loses" — and the loser's grudge (an ember) re-ignites the loop. Counter +1, peace drops again.
    * THE ELDERS: a wide meeting tree (warka) grows, elders sit under it, the loop is pulled up into a small knot
      above the tree and slows; both families come closer and talk (blue speech bubbles).
    * COMPENSATION: cattle and coins (gold) travel from the side that did wrong to the side that was harmed;
      the harmed family stands tall again. Peace meter rises.
    * RECONCILIATION: a handshake (in the two families' colours) and a shared meal; the knot bursts, the loop is gone,
      the counter freezes and the peace meter fills green.
    * EXAMPLES: Gadaa (Oromo), Mada'a (Afar), Xeer (Somali), shimglina — each links to the same three icons:
      dialogue · compensation · reconciliation.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_COMP, C_ELDER, C_EMBER, C_FAM1, C_FAM2, C_LAW, C_RECON, C_REV, C_TALK,  # noqa: E402
                        bowl, bubble, coin, coin_stack, cow, elder, ember, family, gavel, handshake, hut, warka)

Q = json.loads((HERE / "script.json").read_text())["question"]

# ------------------------------------------------------------------ stage geometry (local units → scene)
if PORTRAIT:
    S, O = 0.76, np.array([-0.3, -1.5 + 2.0 * 0.76, 0])
    G = dict(hut_x=3.6, hut_s=0.75, fam_x=2.9, fam_s=1.2, ts=1.0)
    TOP = dict(chip=np.array([-0.3, 3.55, 0]), counter=np.array([-0.3, 2.75, 0]), meter=np.array([-0.3, 2.05, 0]))
    HK = dict(title=4.4, stage=np.array([-0.3, 2.2, 0]), s=0.58, left=np.array([-1.75, -0.3, 0]),
              right=np.array([1.15, -0.3, 0]), icon=1.05)
else:
    S, O = 1.1, np.array([0.0, -0.05, 0])
    G = dict(hut_x=4.75, hut_s=1.0, fam_x=3.55, fam_s=1.45, ts=1.0)
    TOP = dict(chip=np.array([0.0, 2.72, 0]), counter=np.array([-4.3, 3.3, 0]), meter=np.array([4.3, 3.3, 0]))
    HK = dict(title=3.0, stage=np.array([0.0, -0.45, 0]), s=0.75, left=np.array([-3.6, 1.45, 0]),
              right=np.array([3.6, 1.45, 0]), icon=1.1)

GROUND = -2.0                       # local ground line
LOOP0 = dict(cx=0.0, cy=-0.6, rx=2.7, ry=0.95)      # the full revenge loop between the families
KNOT = dict(cx=0.0, cy=1.35, rx=0.9, ry=0.3)         # the loop pulled up above the elders' tree


def pt(x, y, s=None, o=None):
    s = S if s is None else s
    o = O if o is None else o
    return o + s * np.array([x, y, 0.0])


class RevengeLoop:
    """n red arcs chasing each other round an ellipse; every parameter is a ValueTracker (local stage units), so the
    loop can spin up, slow down, shrink into a knot and fade. `phase` advances by itself at `speed` rad/s."""

    def __init__(self, s=None, o=None, n=4, w=9, **geo):
        g = dict(LOOP0, **geo)
        self.s, self.o = (S if s is None else s), (O if o is None else o)
        self.cx, self.cy = ValueTracker(g["cx"]), ValueTracker(g["cy"])
        self.rx, self.ry = ValueTracker(g["rx"]), ValueTracker(g["ry"])
        self.op, self.speed, self.phase = ValueTracker(1.0), ValueTracker(0.0), ValueTracker(0.0)
        self.phase.add_updater(lambda m, dt: m.increment_value(dt * self.speed.get_value()))
        self.n, self.w = n, w
        self.mob = always_redraw(self.draw)

    def draw(self):
        op = self.op.get_value()
        if op <= 0.01:
            return VGroup()
        cx, cy, rx, ry = (v.get_value() for v in (self.cx, self.cy, self.rx, self.ry))
        c = pt(cx, cy, self.s, self.o)
        RX, RY = rx * self.s, ry * self.s
        g = VGroup()
        track = Ellipse(width=2 * RX, height=2 * RY, stroke_color=C_REV, stroke_width=2, stroke_opacity=0.25 * op
                        ).move_to(c)
        g.add(track)
        tip = 0.14 + 0.06 * min(1.0, RX)
        for k in range(self.n):
            a0 = self.phase.get_value() + k * TAU / self.n
            a1 = a0 + TAU / self.n * 0.62
            ts = np.linspace(a0, a1, 14)
            pts = [c + np.array([RX * np.cos(t), RY * np.sin(t), 0]) for t in ts]
            arc = VMobject(stroke_color=C_REV, stroke_width=self.w * min(1.0, 0.45 + RX / 3), stroke_opacity=op)
            arc.set_points_smoothly(pts)
            d = np.array([-RX * np.sin(a1), RY * np.cos(a1), 0])
            d = d / (np.linalg.norm(d) + 1e-9)
            head = Triangle(fill_color=C_REV, fill_opacity=op, stroke_width=0).scale(tip)
            head.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(pts[-1] + d * tip * 0.3)
            g.add(arc, head)
        return g

    def add_to(self, scene):
        scene.add(self.phase, self.mob)
        return self


class Q05(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q5"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: punishment or reconciliation?
    def beat_hook(self, c):
        s, o = HK["s"], HK["stage"]
        h1 = hut(G["hut_s"]).scale(s).move_to(pt(-G["hut_x"], GROUND, s, o), aligned_edge=DOWN)
        h2 = hut(G["hut_s"]).scale(s).move_to(pt(G["hut_x"], GROUND, s, o), aligned_edge=DOWN)
        f1 = family(C_FAM1, s=G["fam_s"] * s).move_to(pt(-G["fam_x"], GROUND, s, o), aligned_edge=DOWN)
        f2 = family(C_FAM2, s=G["fam_s"] * s).move_to(pt(G["fam_x"], GROUND, s, o), aligned_edge=DOWN)
        loop = RevengeLoop(s=s, o=o)
        title = am("ቅጣት ወይስ እርቅ?", L["title"] - 4, weight=BOLD, color=INK)
        fit(title).move_to(L["cx"] * RIGHT + UP * HK["title"])
        gv = gavel(HK["icon"]).move_to(HK["left"])
        hs = handshake(HK["icon"] * 0.95).move_to(HK["right"])
        self.sfx("whoosh", -8)
        self.play(FadeIn(VGroup(h1, h2), shift=UP * 0.2), FadeIn(f1, shift=RIGHT * 0.3), FadeIn(f2, shift=LEFT * 0.3),
                  FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.14))
        loop.add_to(self)
        self.play(loop.speed.animate.set_value(5.0), run_time=c.t(0.2), rate_func=rush_into)
        c.until(self.at(c, "ቅጣት"))
        self.sfx("pop", -8)
        self.play(FadeIn(gv, shift=DOWN * 0.3, scale=1.3), run_time=c.t(0.08))
        c.until(self.at(c, "እርቅ"))
        self.sfx("pop", -8)
        self.play(FadeIn(hs, shift=DOWN * 0.3, scale=1.3), run_time=c.t(0.08))
        self.play(Indicate(title[-1], color=C_ACC, scale_factor=1.6), Wiggle(gv), Wiggle(hs),
                  run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ question card
    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        self.trap_words = []
        uls = VGroup()
        for i, w, mk in ((0, "formal", "መደበኛ"), (1, "formal", "ሕግና"), (2, "punishments", "ቅጣት")):
            c.until(self.at(c, mk))
            word = self.phrase(self.opts[i], w)
            if not len(word):
                continue
            ul = Underline(word, color=C_LAW, stroke_width=5, buff=0.05)
            uls.add(ul)
            self.trap_words.append(word)
            self.sfx("pop", -12)
            self.play(word.animate.set_color(C_LAW), Create(ul), self.opts[i][0].animate.set_stroke(C_LAW, width=4),
                      run_time=min(0.45, c.t(0.08)))
        c.until(self.at(c, "ግን"))
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        box = SurroundingRectangle(grp, color=C_ACC, buff=0.07, corner_radius=0.08)
        box.stretch_to_fit_width(grp.width + 0.06)
        c.until(self.at(c, "ባህላዊ"))
        self.sfx("pop", -8)
        self.play(Create(box), grp.animate.set_color(C_ACC).scale(1.2), run_time=c.t(0.1))
        self.play(grp.animate.scale(1 / 1.2), Wiggle(box), run_time=max(1 / 30, c.left(0.6)))
        self.trap_uls = uls

    def reset_card(self):
        for w in getattr(self, "trap_words", []):
            w.set_color(INK)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        self.q_hl.set_color(C_BAD)

    # ------------------------------------------------------------------ the stage: two villages + readouts
    def build_stage(self):
        hs = G["hut_s"] * S
        self.h1 = hut(hs, band=C_FAM1).move_to(pt(-G["hut_x"], GROUND), aligned_edge=DOWN)
        self.h2 = hut(hs, band=C_FAM2).move_to(pt(G["hut_x"], GROUND), aligned_edge=DOWN)
        self.f1 = family(C_FAM1, s=G["fam_s"] * S).move_to(pt(-G["fam_x"], GROUND), aligned_edge=DOWN)
        self.f2 = family(C_FAM2, s=G["fam_s"] * S).move_to(pt(G["fam_x"], GROUND), aligned_edge=DOWN)
        self.ground = Line(pt(-G["hut_x"] - 0.85, GROUND), pt(G["hut_x"] + 0.85, GROUND), color="#475569", stroke_width=4)
        self.rev = ValueTracker(0)
        self.peace = ValueTracker(40)
        size = 30 if PORTRAIT else 30
        lab = am("የበቀል ድርጊቶች", size - 4, color=C_REV, weight=BOLD)
        val = self.readout("", self.rev, "", decimals=0, color=C_REV, size=size + 10)
        self.counter = VGroup(lab, val).arrange(RIGHT, buff=0.3).move_to(TOP["counter"])
        w = 2.4 if PORTRAIT else 2.3
        frame = RoundedRectangle(corner_radius=0.1, width=w, height=0.34, stroke_color=DIM, stroke_width=3)
        plab = am("ሰላም", size - 4, color=C_RECON, weight=BOLD)
        pval = self.readout("", self.peace, "%", decimals=0, color=INK, size=size)
        meter = VGroup(plab, frame, pval).arrange(RIGHT, buff=0.25).move_to(TOP["meter"])

        def fill_bar():
            p = max(0.0, min(1.0, self.peace.get_value() / 100))
            col = interpolate_color(ManimColor(C_REV), ManimColor(C_RECON), p)
            bar = Rectangle(width=max(0.001, (w - 0.08) * p), height=0.24, fill_color=col, fill_opacity=1,
                            stroke_width=0)
            return bar.move_to(frame.get_left() + RIGHT * (0.04 + bar.width / 2))
        self.bar = always_redraw(fill_bar)
        self.meter = VGroup(meter, self.bar)
        self.chip_m = None

    def stage_chip(self, text, color, latin=None, rt=0.4):
        parts = [am(text, 30 if PORTRAIT else 32, color=color, weight=BOLD)]
        if latin:
            parts.append(lat(latin, 24 if PORTRAIT else 26, color=color))
        g = VGroup(*parts).arrange(RIGHT, buff=0.25)
        box = SurroundingRectangle(g, buff=0.16, corner_radius=0.14, color=color, stroke_width=3, fill_color=BG,
                                   fill_opacity=0.9)
        chip = VGroup(box, g).move_to(TOP["chip"])
        fit(chip, L["max_w"] - 0.2)
        anims = [FadeIn(chip, shift=DOWN * 0.2)]
        if self.chip_m is not None:
            anims.append(FadeOut(self.chip_m, shift=UP * 0.2))
        self.play(*anims, run_time=rt)
        if self.chip_m is not None:
            self.remove(self.chip_m)
        self.chip_m = chip

    def head_pt(self, f):
        return f.get_top() + UP * 0.08

    def blow(self, src, dst, rt):
        """one revenge act: a red arrow flies from family src to family dst, which flashes red."""
        a, b = self.head_pt(src), self.head_pt(dst)
        arr = CurvedArrow(a, b, angle=0.9 if a[0] < b[0] else 0.9, color=C_REV, stroke_width=7,
                          tip_length=0.25).set_z_index(8)
        self.sfx("whoosh", -10)
        self.play(Create(arr), run_time=rt * 0.5)
        self.sfx("wrong", -14)
        self.play(FadeOut(arr), Flash(dst.get_center(), color=C_REV, line_length=0.25, num_lines=10, flash_radius=0.45),
                  Indicate(dst, color=C_REV, scale_factor=1.12), run_time=rt * 0.5)

    def beat_cycle(self, c):
        self.build_stage()
        self.loop = RevengeLoop()
        self.sfx("whoosh", -10)
        self.play(Create(self.ground), FadeIn(VGroup(self.h1, self.h2), shift=UP * 0.2),
                  FadeIn(self.f1, shift=RIGHT * 0.3), FadeIn(self.f2, shift=LEFT * 0.3), run_time=c.t(0.08))
        self.play(FadeIn(self.counter), FadeIn(self.meter), run_time=0.35)
        self.stage_chip("የበቀል ዑደት", C_REV, "revenge cycle", rt=0.35)
        c.until(self.at(c, "ሲጎዳ"))
        self.blow(self.f1, self.f2, min(1.0, c.t(0.1)))
        self.play(self.peace.animate.set_value(30), run_time=0.3)
        c.until(self.at(c, "ቤተሰቡ"))
        self.blow(self.f2, self.f1, min(1.0, c.t(0.1)))
        self.play(self.rev.animate.set_value(1), self.peace.animate.set_value(20), run_time=0.3)
        c.until(self.at(c, "ሌላኛው"))
        self.blow(self.f1, self.f2, min(1.0, c.t(0.1)))
        self.play(self.rev.animate.set_value(2), self.peace.animate.set_value(12), run_time=0.3)
        c.until(self.at(c, "ዑደቱም"))
        self.loop.add_to(self)
        self.sfx("whoosh", -6)
        rt = max(1.0, c.left(0.9))
        self.play(self.loop.speed.animate.set_value(7.0), self.rev.animate.set_value(9), self.peace.animate.set_value(0),
                  Wiggle(self.f1), Wiggle(self.f2), run_time=rt, rate_func=rush_into)

    # ------------------------------------------------------------------ punishment only: winner, loser, grudge
    def court_parts(self):
        bench = RoundedRectangle(corner_radius=0.08, width=2.2 * S, height=0.55 * S, fill_color="#2E1065",
                                 fill_opacity=1, stroke_color=C_LAW, stroke_width=3).move_to(pt(0, 0.7))
        lbl = am("ፍርድ ቤት", 24 if PORTRAIT else 28, color=C_LAW, weight=BOLD).move_to(bench)
        gv = gavel(0.75 * S, color=C_LAW).next_to(bench, UP, buff=0.05)
        return VGroup(bench, lbl), gv

    def tag(self, text, color, f, mark):
        t = am(text, 22 if PORTRAIT else 26, color=color, weight=BOLD)
        g = VGroup(mark.scale(0.6), t).arrange(RIGHT, buff=0.12)
        return g.next_to(f, UP, buff=0.18)

    def beat_court(self, c, words=("ያሸንፋል", "ይሸነፋል", "ቂሙ", "ያገረሻል"), chip=True):
        bench, gv = self.court_parts()
        if chip:
            self.stage_chip("ቅጣት ብቻ", C_LAW, "punishment / formal law", rt=c.t(0.06))
        self.play(FadeIn(bench, shift=DOWN * 0.2), FadeIn(gv, shift=DOWN * 0.3), run_time=c.t(0.07))
        self.sfx("tick", -4)
        self.play(Rotate(gv[1], 25 * DEGREES, about_point=gv[1][0].get_bottom()), rate_func=there_and_back,
                  run_time=0.4)
        self.play(self.loop.speed.animate.set_value(0.0), self.loop.op.animate.set_value(0.25),
                  self.peace.animate.set_value(35), Flash(gv.get_bottom(), color=C_LAW, flash_radius=0.4),
                  run_time=min(0.8, c.t(0.08)))
        win = self.tag("አሸናፊ", C_LAW, self.f2, check_mark(color=C_LAW))
        lose = self.tag("ተሸናፊ", C_EMBER, self.f1, x_mark(color=C_EMBER))
        c.until(self.at(c, words[0]))
        self.sfx("pop", -10)
        self.play(FadeIn(win, shift=DOWN * 0.2), run_time=0.35)
        if words[1]:
            c.until(self.at(c, words[1]))
        self.sfx("pop", -10)
        self.play(FadeIn(lose, shift=DOWN * 0.2), self.f1.animate.set_opacity(0.6), run_time=0.35)
        c.until(self.at(c, words[2]))
        em = ember(0.75 * S).next_to(lose, UP, buff=0.12).set_z_index(9)
        self.sfx("pop", -8)
        self.play(GrowFromCenter(em), run_time=0.4)
        self.play(em.animate.scale(1.35), rate_func=there_and_back, run_time=0.5)
        if words[3]:
            c.until(self.at(c, words[3]))
        else:
            c.until(c.dur - 1.6)
        self.f1.set_opacity(1)
        self.blow(self.f1, self.f2, min(1.0, c.left(0.45)))
        self.play(self.loop.op.animate.set_value(1.0), self.loop.speed.animate.set_value(6.0),
                  self.rev.animate.set_value(self.rev.get_value() + 1), self.peace.animate.set_value(8),
                  FadeOut(gv), bench.animate.set_opacity(0.35), run_time=max(1 / 30, c.left(0.85)))
        self.court = VGroup(bench, gv, win, lose, em)

    # ------------------------------------------------------------------ the elders under the tree
    def elders_parts(self):
        tr = warka(4.4).scale(S).move_to(pt(0, GROUND), aligned_edge=DOWN).set_z_index(-2)
        es = 1.3 * S
        e1 = elder(es, stick_right=False).move_to(pt(-1.05, GROUND), aligned_edge=DOWN)
        e2 = elder(es).move_to(pt(1.05, GROUND), aligned_edge=DOWN)
        return tr, VGroup(e1, e2)

    def to_knot(self, rt, speed=1.6):
        lp = self.loop
        self.play(lp.cx.animate.set_value(KNOT["cx"]), lp.cy.animate.set_value(KNOT["cy"]),
                  lp.rx.animate.set_value(KNOT["rx"]), lp.ry.animate.set_value(KNOT["ry"]),
                  lp.speed.animate.set_value(speed), lp.op.animate.set_value(1.0), run_time=rt)

    def move_families(self, x, rt, extra=()):
        self.play(self.f1.animate.move_to(pt(-x, GROUND), aligned_edge=DOWN),
                  self.f2.animate.move_to(pt(x, GROUND), aligned_edge=DOWN), *extra, run_time=rt)

    def talk(self, rt):
        b1 = bubble(C_TALK, 0.9 * S, tail=LEFT).next_to(self.f1, UP, buff=0.12).shift(RIGHT * 0.3 * S)
        b2 = bubble(C_TALK, 0.9 * S, tail=RIGHT).next_to(self.f2, UP, buff=0.12).shift(LEFT * 0.3 * S)
        return b1, b2

    def beat_elders(self, c):
        self.drop(self.court, rt=c.t(0.05))
        self.stage_chip("ባህላዊ ሥርዓት", C_TALK, "indigenous", rt=c.t(0.05))
        tr, els = self.elders_parts()
        self.tree, self.els = tr, els
        c.until(self.at(c, "ሽማግሌዎች"))
        self.sfx("whoosh", -10)
        self.play(GrowFromEdge(tr, DOWN), run_time=c.t(0.09))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.2) for e in els], lag_ratio=0.3), run_time=c.t(0.06))
        c.until(self.at(c, "ያቀራርባሉ"))
        self.to_knot(c.t(0.1))
        self.move_families(2.7, c.t(0.07), extra=[self.peace.animate.set_value(25)])
        b1, b2 = self.talk(0)
        c.until(self.at(c, "ሁሉም ይናገራል"))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, scale=0.5), run_time=0.3)
        self.play(Indicate(b1[3], color=WHITE), run_time=0.35)
        self.sfx("pop", -10)
        self.play(FadeIn(b2, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ይደመጣል"))
        self.play(*[e.animate.shift(DOWN * 0.06) for e in els], rate_func=there_and_back, run_time=0.4)
        self.play(*[Indicate(e, color=C_TALK, scale_factor=1.1) for e in els], self.peace.animate.set_value(35),
                  self.loop.speed.animate.set_value(1.0), run_time=max(1 / 30, c.left(0.8)))
        self.bubbles = VGroup(b1, b2)

    # ------------------------------------------------------------------ compensation: cattle + coins
    def pay(self, mob, rt, y_apex=-0.75):
        """mob travels on an arc from the wrongdoer's family (left) to the harmed family (right)."""
        a = self.f1.get_top() + RIGHT * 0.2 * S + UP * 0.1
        b = self.f2.get_top() + LEFT * 0.2 * S + UP * 0.1
        mid = np.array([(a[0] + b[0]) / 2, pt(0, y_apex)[1], 0])
        path = VMobject().set_points_smoothly([a, (a + mid) / 2 + UP * 0.12 * S, mid, (mid + b) / 2 + UP * 0.12 * S, b])
        mob.move_to(a).set_z_index(10)
        self.add(mob)
        self.play(MoveAlongPath(mob, path), run_time=rt, rate_func=smooth)
        return mob

    def beat_comp(self, c, markers=("ከብት", "ገንዘብ", "ክብሩ"), chip=True):
        if chip:
            self.stage_chip("ካሳ", C_COMP, "compensation", rt=c.t(0.05))
        if getattr(self, "bubbles", None) is not None:
            self.drop(self.bubbles, rt=0.25)
            self.bubbles = None
        cows = VGroup(cow(0.55 * S), cow(0.48 * S))
        coins = coin_stack(3, 0.16 * S)
        c.until(self.at(c, markers[0]))
        self.sfx("whoosh", -12)
        self.pay(cows[0], min(1.2, c.t(0.12)))
        self.play(cows[0].animate.next_to(self.f2, RIGHT, buff=0.05 * S).align_to(self.f2, DOWN).shift(DOWN * 0.02),
                  self.peace.animate.set_value(45), run_time=0.3)
        self.pay(cows[1], min(1.0, c.t(0.1)))
        self.play(cows[1].animate.next_to(cows[0], UP, buff=-0.08 * S).shift(RIGHT * 0.15 * S),
                  self.peace.animate.set_value(52), run_time=0.3)
        if markers[1]:
            c.until(self.at(c, markers[1]))
        self.sfx("tick", -8)
        self.pay(coins, min(1.0, c.t(0.1)))
        self.play(coins.animate.next_to(self.f2, LEFT, buff=0.05 * S).align_to(self.f2, DOWN),
                  self.peace.animate.set_value(60), run_time=0.3)
        if markers[2]:
            c.until(self.at(c, markers[2]))
        self.sfx("sparkle", -10)
        self.play(self.f2.animate.scale(1.12, about_edge=DOWN), Flash(self.f2.get_top(), color=C_COMP, line_length=0.25,
                                                                      flash_radius=0.4),
                  self.peace.animate.set_value(70), self.loop.speed.animate.set_value(0.5),
                  self.loop.rx.animate.set_value(0.6), self.loop.ry.animate.set_value(0.22),
                  run_time=max(1 / 30, c.left(0.6) if markers[2] else 0.6))
        self.paid = VGroup(cows, coins)

    # ------------------------------------------------------------------ reconciliation: handshake + meal
    def beat_recon(self, c, markers=("ይጨባበጣሉ", "ይበላሉ", "ይሰበራል"), chip=True):
        if chip:
            self.stage_chip("እርቅ", C_RECON, "reconciliation", rt=c.t(0.05))
        hs = handshake(0.85 * S, c1=C_FAM1, c2=C_FAM2).move_to(pt(0, -0.55)).set_z_index(10)
        plate = BackgroundRectangle(hs, color=BG, fill_opacity=0.0)
        meal = bowl(0.95 * S).move_to(pt(0, GROUND), aligned_edge=DOWN).set_z_index(9)
        c.until(self.at(c, markers[0]))
        self.sfx("pop", -8)
        self.move_families(2.2, 0.4, extra=[self.drop_paid_anim()])
        self.play(GrowFromCenter(hs), self.peace.animate.set_value(82), run_time=0.45)
        self.play(Indicate(hs, color=C_RECON, scale_factor=1.12), run_time=0.4)
        c.until(self.at(c, markers[1]))
        self.sfx("pop", -10)
        self.play(FadeIn(meal, shift=UP * 0.2), self.peace.animate.set_value(92), run_time=0.45)
        c.until(self.at(c, markers[2]))
        lp = self.loop
        knot_c = pt(lp.cx.get_value(), lp.cy.get_value())
        self.sfx("sparkle", -6)
        self.play(lp.op.animate.set_value(0.0), lp.rx.animate.set_value(0.05), lp.ry.animate.set_value(0.02),
                  Flash(knot_c, color=C_RECON, line_length=0.35, num_lines=14, flash_radius=0.5),
                  self.peace.animate.set_value(100), self.counter.animate.set_opacity(0.45),
                  run_time=min(0.8, c.left(0.5)))
        self.play(Indicate(self.meter[0][1], color=C_RECON, scale_factor=1.08),
                  Flash(self.meter[0][1].get_right(), color=C_RECON, flash_radius=0.3),
                  run_time=max(1 / 30, c.left(0.7)))
        self.recon = VGroup(hs, meal, plate)

    def drop_paid_anim(self):
        paid = getattr(self, "paid", None)
        if paid is None:
            return Wait(0.01)
        return paid.animate.set_opacity(0.0)

    # ------------------------------------------------------------------ examples: same three ingredients
    def beat_examples(self, c):
        items = [("Gadaa", "ኦሮሞ"), ("Mada'a", "አፋር"), ("Xeer", "ሶማሌ"), ("Shimglina", "ሽምግልና")]
        tiles = VGroup()
        for en, amh in items:
            t1 = lat(en, 30 if PORTRAIT else 34, color=INK, weight=BOLD)
            t2 = am(amh, 24 if PORTRAIT else 26, color=DIM)
            g = VGroup(t1, t2).arrange(DOWN, buff=0.12)
            box = RoundedRectangle(corner_radius=0.16, width=2.7 if PORTRAIT else 2.7, height=1.35,
                                   stroke_color=DIM, stroke_width=2.5, fill_color=C_CARD, fill_opacity=1)
            tiles.add(VGroup(box, g.move_to(box)))
        if PORTRAIT:
            tiles.arrange_in_grid(2, 2, buff=(0.3, 0.3)).move_to(L["cx"] * RIGHT + UP * 2.9)
        else:
            tiles.arrange(RIGHT, buff=0.35).move_to(UP * 1.85)
        ing = VGroup()
        for icon, word, col in ((bubble(C_TALK, 0.8), "ውይይት", C_TALK), (coin_stack(3, 0.18), "ካሳ", C_COMP),
                                (handshake(0.5, c1=C_RECON, c2=C_RECON), "እርቅ", C_RECON)):
            g = VGroup(icon, am(word, 30 if PORTRAIT else 32, color=col, weight=BOLD)).arrange(DOWN, buff=0.18)
            ing.add(g)
        ing.arrange(RIGHT, buff=0.9 if PORTRAIT else 1.4)
        ing.move_to(L["cx"] * RIGHT + (DOWN * 0.6 if PORTRAIT else DOWN * 1.25))
        frame = SurroundingRectangle(ing, buff=0.3, corner_radius=0.2, color=C_ACC, stroke_width=3)
        for k, mk in enumerate(("ገዳ", "ማዳ", "ሄርና", "ሽምግልና")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(tiles[k], shift=UP * 0.2), run_time=min(0.45, c.t(0.06)))
        links = VGroup(*[Line(t.get_bottom(), frame.get_top(), color=DIM, stroke_width=2.5) for t in tiles]
                       ).set_z_index(-1)
        c.until(self.at(c, "ሁሉም"))
        self.play(Create(links), Create(frame), run_time=0.45)
        for k, mk in enumerate(("በውይይት", "በካሳና", "በእርቅ")):
            c.until(self.at(c, mk))
            self.sfx("pop", -10)
            self.play(FadeIn(ing[k], scale=0.6), run_time=0.35)
        self.play(*[t[0].animate.set_stroke(C_ACC, width=3) for t in tiles], Indicate(ing, color=C_ACC, scale_factor=1.05),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ answer (tag never covers option D's text)
    def beat_answer(self, c, key, verdicts, head="ትክክለኛው መልስ"):
        """Kit beat_answer, but when the tag would cover the answer's own words (D wraps in 9:16), the tag sits beside
        the answer's SHORTER last line (inside the row, left of the ✓) instead of on the top border.
        (Copied from Economics Q5.)"""
        k = list(verdicts).index(key)
        row = self.opts[k]
        last = row[2][-1]
        tag = self.badge("ANSWER  " + key, color=C_ACC, size=22)
        right_lim = row[0].get_right()[0] - (0.75 if PORTRAIT else 0.85)
        top_right = VGroup(*row[1:]).get_right()[0]
        room = right_lim - last.get_right()[0] - 0.25
        if right_lim - top_right < tag.width + 0.3:
            self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
            if room >= 0.7:     # beside the (shorter) last line, inside the row
                tag.scale_to_fit_height(min(tag.height, row[0].height - 0.12, max(0.3, last.height * 1.3)))
                if tag.width > room:
                    tag.scale_to_fit_width(room)
                tag.move_to([right_lim - 0.1 - tag.width / 2, last.get_y(), 0]).set_z_index(15)
            else:               # on the top border, thin enough to stay inside the row's text padding
                pad = row[0].get_top()[1] - VGroup(*row[2]).get_top()[1]
                tag.scale_to_fit_height(max(0.24, 2 * pad - 0.06))
                tag.move_to([right_lim - tag.width / 2, row[0].get_top()[1], 0])
                plate = BackgroundRectangle(tag, color="#2A2610", fill_opacity=1, buff=0.01)
                tag = VGroup(plate, tag).set_z_index(15)
            for r in self.opts:
                r[0].set_stroke(DIM, width=2.5)
            self.play(FadeIn(self.qcard), run_time=c.t(0.12))
            marks = VGroup()
            for i, L_ in enumerate(verdicts):
                m = self.mark(i, ok=verdicts[L_])
                marks.add(m)
                self.sfx("pop", -16)
                self.play(FadeIn(m, scale=0.5), run_time=c.t(0.07))
            self.sfx("sparkle", -6)
            self.sfx("ding", -10, 0.1)
            self.play(row[0].animate.set_stroke(C_ACC, width=7).set_fill("#2A2610", opacity=1),
                      *[self.opts[j].animate.set_opacity(0.45) for j in range(len(verdicts)) if j != k],
                      FadeIn(tag, shift=LEFT * 0.2), run_time=c.t(0.18))
            self.play(Flash(row[1], color=C_ACC, line_length=0.35, num_lines=14), run_time=c.left(0.6))
            self.answer_grp = VGroup(marks, tag)
            self.answer_tag, self.answer_k = tag, k
            return
        super().beat_answer(c, key, verdicts, head)

    # ------------------------------------------------------------------ TikTok: elders + compensation + reconciliation
    def beat_tt_elders(self, c):
        self.drop(self.court, rt=0.25)
        self.stage_chip("ሽማግሌዎች", C_TALK, "elders", rt=0.3)
        tr, els = self.elders_parts()
        self.tree, self.els = tr, els
        self.play(GrowFromEdge(tr, DOWN), LaggedStart(*[FadeIn(e, shift=UP * 0.2) for e in els], lag_ratio=0.3),
                  run_time=min(0.8, c.t(0.08)))
        self.to_knot(0.6)
        self.move_families(2.7, 0.4)
        b1, b2 = self.talk(0)
        c.until(self.at(c, "ያነጋግራሉ"))
        self.sfx("pop", -10)
        self.play(FadeIn(b1, scale=0.5), FadeIn(b2, scale=0.5), self.peace.animate.set_value(30), run_time=0.4)
        self.bubbles = VGroup(b1, b2)
        c.until(self.at(c, "ካሳ"))
        self.stage_chip("ካሳ", C_COMP, "compensation", rt=0.25)
        self.drop(self.bubbles, rt=0.2)
        self.bubbles = None
        cw, coins = cow(0.55 * S), coin_stack(3, 0.16 * S)
        self.sfx("whoosh", -12)
        self.pay(cw, 0.7)
        self.play(cw.animate.next_to(self.f2, RIGHT, buff=0.05 * S).align_to(self.f2, DOWN),
                  self.peace.animate.set_value(50), run_time=0.2)
        self.pay(coins, 0.6)
        self.play(coins.animate.next_to(self.f2, LEFT, buff=0.05 * S).align_to(self.f2, DOWN),
                  self.peace.animate.set_value(65), self.loop.speed.animate.set_value(0.5), run_time=0.2)
        self.paid = VGroup(cw, coins)
        c.until(self.at(c, "እርቅ"))
        self.stage_chip("እርቅ", C_RECON, "reconciliation", rt=0.25)
        hs = handshake(0.85 * S, c1=C_FAM1, c2=C_FAM2).move_to(pt(0, -0.55)).set_z_index(10)
        meal = bowl(0.95 * S).move_to(pt(0, GROUND), aligned_edge=DOWN).set_z_index(9)
        self.move_families(2.2, 0.3, extra=[self.drop_paid_anim()])
        self.sfx("pop", -8)
        self.play(GrowFromCenter(hs), FadeIn(meal, shift=UP * 0.2), self.peace.animate.set_value(85), run_time=0.45)
        c.until(self.at(c, "ዑደቱ"))
        lp = self.loop
        knot_c = pt(lp.cx.get_value(), lp.cy.get_value())
        self.sfx("sparkle", -6)
        self.play(lp.op.animate.set_value(0.0), lp.rx.animate.set_value(0.05), lp.ry.animate.set_value(0.02),
                  Flash(knot_c, color=C_RECON, line_length=0.35, num_lines=14, flash_radius=0.5),
                  self.peace.animate.set_value(100), self.counter.animate.set_opacity(0.45),
                  run_time=min(0.8, c.left(0.5)))
        self.play(Indicate(hs, color=C_RECON, scale_factor=1.12), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        f = 26 if PORTRAIT else 30
        l1 = lat("Indigenous conflict resolution =", f, color="#C7D2FE", weight=BOLD)
        words = VGroup(am("ውይይት", f + 4, color=C_TALK, weight=BOLD), lat("+", f + 4, color=DIM),
                       am("ካሳ", f + 4, color=C_COMP, weight=BOLD), lat("+", f + 4, color=DIM),
                       am("እርቅ", f + 4, color=C_RECON, weight=BOLD), check_mark(r=0.2)).arrange(RIGHT, buff=0.22)
        l3 = VGroup(lat("formal law ·", f - 4, color=DIM), am("ቅጣት ብቻ", f - 4, color=DIM), x_mark(r=0.16)
                    ).arrange(RIGHT, buff=0.2)
        g = self.card("የፈተና ምክር", [l1, words, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "ባህላዊ"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        for k, mk in enumerate(("ውይይትን", "ካሳንና", "እርቅን")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(VGroup(*content[2][2 * k:2 * k + 2]), shift=UP * 0.15), run_time=0.35)
        self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(content[2], color=C_ACC, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": False, "C": False, "D": True}
_W = 22 if PORTRAIT else 24
WHY = {"A": [lat("formal law", _W, color=C_LAW, weight=BOLD), am("≠ ባህላዊ", _W, color=C_LAW, weight=BOLD)],
       "B": [am("የመንግሥት ሕግ ሥርዓት", _W, color=C_LAW, weight=BOLD)],
       "C": [am("ቅጣት → ቂም ይቀራል", _W, color=C_EMBER, weight=BOLD)]}
RECAP = ["በቀል = የማያቆም ዑደት", "ቅጣት ብቻ → ቂም ይቀራል", "ካሳ + እርቅ → ሰላም"]


# =============================================================== YouTube 16:9
class YouTube(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("indigenous",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            c.until(self.at(c, "ባህላዊ"))
            self.play(Indicate(self.q_hl, color=C_ACCENT, scale_factor=1.2), run_time=min(0.8, c.left(0.5)))
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("cycle") as c:
            self.clear(c.t(0.05))
            self.beat_cycle(c)
        with self.cue("court") as c:
            self.beat_court(c)
        with self.cue("elders") as c:
            self.beat_elders(c)
        with self.cue("comp") as c:
            self.beat_comp(c)
        with self.cue("recon") as c:
            self.beat_recon(c)
        with self.cue("examples") as c:
            self.clear(c.t(0.06))
            self.beat_examples(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 6, "የሕዝብ ዕድገት፦ ራዲካል ንድፈ ሐሳብ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q05):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("indigenous",))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            c.until(self.at(c, "ባህላዊ"))
            self.play(Indicate(self.q_hl, color=C_ACCENT, scale_factor=1.2), run_time=c.t(0.1))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.8)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("cycle") as c:
            self.clear(c.t(0.05))
            self.beat_cycle(c)
        with self.cue("tt_court") as c:
            self.beat_court(c, words=("አሸናፊና", None, "ቂሙ", None))
        with self.cue("tt_elders") as c:
            self.beat_tt_elders(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 6", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
