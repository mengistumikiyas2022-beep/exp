"""2017 E.C. Geography · Question 4 — good governance of natural resources = collaborative management (A).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * HOOK: a forest by a river; a banned EIA check sheet on one side, a ring of joined hands on the other (both
      drawn in the same neutral white) — "ban, or work together?"
    * THE TRAP (D, "prohibiting" sounds protective): an EIA is a GATE before a project. A bulldozer stops at the
      barrier while the check sheet ticks water / forest / people. Ban the assessment and the gate is torn out:
      the bulldozer drives straight through, trees topple, the river turns brown.
    * THE HOUSE: good governance is a roof over the resource (trees under it), held up by four pillars, one colour
      each: participation (blue), transparency (teal — the EIA's colour too), accountability (orange), equity (pink).
      Live readout: pillars still standing (4/4).
    * B knocks out participation, C (influential minority on a podium) knocks out equity, D (banned EIA sheet)
      knocks out transparency: each pillar crumbles into drums, the roof tilts, then crashes onto the trees.
    * A, collaborative management: farmers, elders, youth and officials join hands in a ring around a tree and a
      drop of water; the ring lights up in the four pillar colours and each pillar rises again, the roof goes back
      up, the trees turn green.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_DEAD, C_EQ, C_MUD, C_PART, C_TRANS, PILLARS, ROLES, House,  # noqa: E402
                        ban, banned_eia, bulldozer, clipboard, few_rule, fewer_people, forest, gate, hand_ring,
                        person, river)

Q = json.loads((HERE / "script.json").read_text())["question"]

if PORTRAIT:
    P = dict(house=np.array([-0.3, 1.2, 0]), W=5.9, H=2.3, roof_h=1.1, am=24, en=20,
             chip=np.array([-0.3, 0.75, 0]), count=np.array([-0.3, 0.3, 0]), panel=np.array([-0.3, -1.4, 0]),
             ring_r=0.92, ring_s=0.66, cnt=28)
    HK = dict(title=4.6, forest=np.array([-0.3, 1.75, 0]), fh=1.45, fs=4.6, river=(-3.0, 2.4, 1.45),
              left=np.array([-1.95, -0.75, 0]), right=np.array([1.25, -0.75, 0]), cb=0.82, rr=1.1, rs=0.72)
    EI = dict(road=0.2, x0=-3.6, x1=3.2, dz=np.array([-2.9, 0, 0]), dz_stop=-1.75, dz_end=2.0, dzs=0.7,
              gate_x=-0.55, gate_h=0.95, arm=1.0, cb=np.array([-0.3, 3.4, 0]), cbs=0.95,
              forest=np.array([1.35, 0, 0]), fh=0.95, fs=2.4, river_y=-0.75, ppl=np.array([-0.3, -1.55, 0]))
else:
    P = dict(house=np.array([-3.3, -1.95, 0]), W=6.0, H=2.6, roof_h=1.25, am=23, en=21,
             chip=np.array([3.6, 3.05, 0]), count=np.array([3.6, 2.2, 0]), panel=np.array([3.6, -0.35, 0]),
             ring_r=1.25, ring_s=0.78, cnt=30)
    HK = dict(title=2.95, forest=np.array([0.0, -0.9, 0]), fh=1.75, fs=3.6, river=(-2.6, 2.6, -1.7),
              left=np.array([-4.75, -0.2, 0]), right=np.array([4.6, -0.2, 0]), cb=1.15, rr=1.45, rs=0.95)
    EI = dict(road=-1.05, x0=-7.2, x1=7.2, dz=np.array([-5.6, 0, 0]), dz_stop=-3.6, dz_end=3.6, dzs=1.55,
              gate_x=-1.55, gate_h=1.5, arm=1.6, cb=np.array([-1.55, 1.95, 0]), cbs=1.12,
              forest=np.array([2.75, 0, 0]), fh=1.75, fs=3.9, river_y=-2.0, ppl=np.array([6.05, 0, 0]))

KNOCK = {"B": 0, "C": 3, "D": 1}          # which pillar each wrong option knocks out
CHIP = {"B": ("participation ↓", "ተሳትፎ", C_PART), "C": ("influential few", "ፍትሐዊነት", C_EQ),
        "D": ("EIA ✗", "ግልጽነት", C_TRANS)}


def zigzag(p0, p1, n=5, amp=0.08, color=C_BAD, w=5):
    p0, p1 = np.array(p0), np.array(p1)
    d = p1 - p0
    nrm = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
    pts = [p0 + d * k / n + nrm * amp * (1 if k % 2 else -1) * (0 < k < n) for k in range(n + 1)]
    return VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(pts)


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: ban, or join hands?
    def beat_hook(self, c):
        fr = forest(5, HK["fh"], HK["fs"], seed=2).move_to(HK["forest"], aligned_edge=DOWN)
        x0, x1, ry = HK["river"]
        rv = river(x0 + HK["forest"][0], x1 + HK["forest"][0], ry)
        title = am("መከልከል ወይስ መተባበር?", L["title"] - 8, weight=BOLD, color=INK)
        fit(title).move_to(L["cx"] * RIGHT + UP * HK["title"])
        left = banned_eia(HK["cb"], color=INK, ban_color=INK).move_to(HK["left"])
        right = hand_ring(HK["rr"], HK["rs"]).move_to(HK["right"])
        self.sfx("whoosh", -8)
        self.play(LaggedStart(*[GrowFromEdge(t, DOWN) for t in fr], lag_ratio=0.12), Create(rv),
                  FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.16))
        c.until(self.at(c, "መከልከል"))
        self.play(FadeIn(left[0], shift=RIGHT * 0.3), run_time=c.t(0.08))
        self.sfx("pop", -6)
        self.play(FadeIn(left[1], scale=1.8), run_time=c.t(0.07))
        c.until(self.at(c, "መተባበር"))
        self.sfx("pop", -10)
        self.play(LaggedStart(*[FadeIn(p, scale=0.4) for p in right[1]], lag_ratio=0.06), FadeIn(right[2]),
                  run_time=c.left(0.3))
        self.play(Create(right[0]), run_time=c.left(0.4))
        self.play(Indicate(title[-1], color=C_ACC, scale_factor=1.6), Wiggle(left), Wiggle(right),
                  run_time=max(1 / 30, c.left(0.8)))
        self.hook = VGroup(fr, rv, title, left, right)

    # ------------------------------------------------------------------ question card
    def opt_rows_in(self, c, markers):
        for i, mk in markers:
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.2)

    def beat_trap(self, c):
        D = self.opts[3]
        word = self.phrase(D, "prohibiting")
        ul = Underline(word, color=C_TRANS, stroke_width=5, buff=0.05) if len(word) else VGroup()
        self.play(D[0].animate.set_stroke(C_TRANS, width=5), word.animate.set_color(C_TRANS), Create(ul),
                  run_time=c.t(0.1))
        s = 22 if PORTRAIT else 24
        chip1 = self.row_chip(3, [am("መከልከል = ጠንካራ ጥበቃ?", s, color=C_TRANS, weight=BOLD)], color=C_TRANS,
                              cover=0.45)
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(3, [am("የሚከለከለው ምንድን ነው", s, color=INK, weight=BOLD),
                                  lat("?", s + 8, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.45)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.1))
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))
        self.trap_ul, self.trap_word = ul, word

    def reset_card(self):
        D = self.opts[3]
        D[0].set_stroke(DIM, width=2.5)
        D[2].set_color(INK)
        self.q_hl.set_color(C_BAD)

    # ------------------------------------------------------------------ the EIA gate
    def beat_eia(self, c):
        y = EI["road"]
        road = Line([EI["x0"], y, 0], [EI["x1"], y, 0], color="#475569", stroke_width=14)
        dash = DashedLine([EI["x0"], y, 0], [EI["x1"], y, 0], color="#94A3B8", stroke_width=3, dash_length=0.2)
        fr = forest(5, EI["fh"], EI["fs"], seed=5).move_to(EI["forest"] + UP * (y + 0.05), aligned_edge=DOWN)
        rv = river(EI["x0"], EI["x1"], EI["river_y"], amp=0.1)
        if PORTRAIT:
            ppl = VGroup(*[person(INK, 0.75) for _ in range(5)]).arrange(RIGHT, buff=0.15).move_to(EI["ppl"])
        else:
            ppl = VGroup(*[person(INK, 0.95) for _ in range(3)]).arrange(RIGHT, buff=0.08)
            ppl.move_to(EI["ppl"] + UP * (y + 0.06), aligned_edge=DOWN)
        dz = bulldozer(EI["dzs"])
        dz.move_to(EI["dz"] + UP * (y + 0.04), aligned_edge=DOWN)
        pj = am("ፕሮጀክት", 26 if not PORTRAIT else 22, color=DIM).next_to(dz, UP, buff=0.12)
        dz_g = VGroup(dz, pj)
        gt = gate(EI["gate_h"], EI["arm"]).move_to([EI["gate_x"], y + 0.04, 0], aligned_edge=DOWN)
        gt.shift(RIGHT * (EI["gate_x"] - gt[0].get_x()))
        cb = clipboard(C_TRANS, EI["cbs"]).move_to(EI["cb"])
        link = DashedLine(cb.get_bottom(), gt[0].get_top() + UP * 0.05, color=C_TRANS, stroke_width=3)
        self.sfx("whoosh", -10)
        self.play(Create(road), Create(dash), Create(rv), LaggedStart(*[GrowFromEdge(t, DOWN) for t in fr],
                                                                      lag_ratio=0.1),
                  FadeIn(ppl), run_time=c.t(0.12))
        self.add(dz_g)
        self.play(FadeIn(gt, shift=DOWN * 0.2), dz_g.animate.shift(RIGHT * (EI["dz_stop"] - dz.get_right()[0])),
                  run_time=c.t(0.12), rate_func=smooth)
        c.until(self.at(c, "የአካባቢ"))
        self.sfx("pop", -10)
        self.play(FadeIn(cb, shift=DOWN * 0.2), Create(link), run_time=c.t(0.08))
        ticks = VGroup()
        for k, (mk, tgt) in enumerate((("ውሃን", rv), ("ደንንና", fr), ("ሕዝብን", ppl))):
            c.until(self.at(c, mk))
            t = check_mark(color=C_TRANS, r=0.16).move_to(cb.boxes[k])
            ticks.add(t)
            self.sfx("tick", -10)
            self.play(FadeIn(t, scale=0.4), Indicate(cb.rows[k][1], color=C_TRANS, scale_factor=1.2),
                      Indicate(tgt, color=C_TRANS, scale_factor=1.04), run_time=c.t(0.08))
        c.until(self.at(c, "ይፈትሻል"))
        self.play(Circumscribe(cb, color=C_TRANS, buff=0.08), run_time=max(1 / 30, c.left(0.6)))
        self.eia = dict(road=road, dash=dash, fr=fr, rv=rv, ppl=ppl, dz=dz_g, gt=gt, cb=cb, link=link, ticks=ticks)

    def beat_eia_ban(self, c):
        e = self.eia
        cb, gt, dz, fr = e["cb"], e["gt"], e["dz"], e["fr"]
        c.until(self.at(c, "መከልከል"))
        stamp = ban(cb.height * 0.42, C_BAD, 14).move_to(cb).set_z_index(10)
        self.sfx("wrong", -10)
        self.play(FadeIn(stamp, scale=1.8), cb.animate.set_opacity(0.4), e["ticks"].animate.set_opacity(0.3),
                  run_time=c.t(0.1))
        c.until(self.at(c, "በሩን"))
        arm, post = gt[1], gt[0]
        self.sfx("whoosh", -8)
        self.play(Rotate(arm, -PI / 2.2, about_point=arm.get_right()), FadeOut(e["link"]), run_time=c.t(0.06))
        self.play(FadeOut(gt, shift=DOWN * 0.4), run_time=c.t(0.05))
        c.until(self.at(c, "ፕሮጀክቱ"))
        dist = EI["dz_end"] - dz[0].get_right()[0]
        rt = c.t(0.25)
        topple = []
        for t in fr:
            if t.get_x() < EI["dz_end"] + 0.3:
                frac = max(0.05, min(0.9, (t.get_left()[0] - dz[0].get_right()[0]) / dist))
                topple.append(Succession(Wait(frac * rt * 0.9),
                                         AnimationGroup(Rotate(t, -PI / 2.3, about_point=t.get_corner(DR)),
                                                        t[1].animate.set_fill(C_DEAD)),
                                         run_time=rt))
        self.sfx("whoosh", -6)
        self.play(dz.animate.shift(RIGHT * dist), *topple, e["rv"].animate.set_color(C_MUD), run_time=rt,
                  rate_func=linear)
        c.until(self.at(c, "ያወድማል"))
        self.sfx("wrong", -10)
        self.play(Wiggle(fr), Indicate(e["rv"], color=C_MUD, scale_factor=1.03),
                  e["ppl"].animate.set_color("#F87171"), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ the governance house
    def build_house(self):
        h = House(P["W"], P["H"], P["roof_h"], am_size=P["am"], en_size=P["en"])
        h.shift(P["house"] - h.base.get_bottom())
        h.xs = [q.get_x() for q in h.pillars]      # absolute x of each pillar (rubble piles, flashes)
        self.hs = h
        self.standing = ValueTracker(0)
        lbl = am("ቆመው ያሉ ምሰሶዎች", P["cnt"] - 6, color=DIM)
        val = self.readout("", self.standing, "/ 4", decimals=0, color=INK, size=P["cnt"] + 6)
        self.count_row = VGroup(lbl, val).arrange(RIGHT, buff=0.3).move_to(P["count"])
        self.chip_m = None
        self.cause = None
        self.fallen = set()

    def beat_house(self, c):
        self.build_house()
        h = self.hs
        self.sfx("whoosh", -10)
        self.play(FadeIn(h.base, shift=UP * 0.2), LaggedStart(*[GrowFromEdge(t, DOWN) for t in h.trees],
                                                              lag_ratio=0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ጣሪያ"))
        lift = 0.55
        h.roof.shift(UP * lift)
        self.play(FadeIn(h.roof, shift=DOWN * 0.4), run_time=c.t(0.08))
        self.play(FadeIn(self.count_row), run_time=0.3)
        for i, mk in enumerate(("ተሳትፎ", "ግልጽነት", "ተጠያቂነት", "ፍትሐዊነት")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(GrowFromEdge(h.pillars[i], DOWN), FadeIn(h.am_labels[i], shift=UP * 0.15),
                      self.standing.animate.set_value(i + 1), run_time=min(0.55, c.t(0.07)))
        self.sfx("tick", -8)
        self.play(h.roof.animate.shift(DOWN * lift), run_time=min(0.4, c.left(0.3)), rate_func=rush_into)
        self.play(Indicate(h.roof, color=WHITE, scale_factor=1.03), Flash(h.roof.get_top(), color=C_ACCENT),
                  run_time=max(1 / 30, c.left(0.6)))
        for m in (h.roof, h.trees, *h.pillars, h.am_labels):
            m.save_state()

    def head_chip(self, letter, en, amh, color):
        disc = Circle(radius=0.27, fill_color=color, fill_opacity=1, stroke_width=0)
        n = lat(letter, 26, color=BG, weight=BOLD).move_to(disc)
        t = VGroup(lat(en, 30, color=color, weight=BOLD),
                   am("→ " + amh + " ✗", 28, color=color, weight=BOLD)).arrange(RIGHT, buff=0.18)
        g = VGroup(VGroup(disc, n), t).arrange(RIGHT, buff=0.22).move_to(P["chip"])
        return fit(g, 6.2 if PORTRAIT else 5.9)

    def swap_chip(self, chip, rt):
        anims = [FadeIn(chip, shift=DOWN * 0.2)]
        if self.chip_m is not None:
            anims.append(FadeOut(self.chip_m, shift=UP * 0.2))
        self.play(*anims, run_time=rt)
        if self.chip_m is not None:
            self.remove(self.chip_m)
        self.chip_m = chip

    def swap_cause(self, mob, rt):
        mob.move_to(P["panel"])
        anims = [FadeIn(mob, scale=0.85)]
        if self.cause is not None:
            anims.append(FadeOut(self.cause))
        self.play(*anims, run_time=rt)
        if self.cause is not None:
            self.remove(self.cause)
        self.cause = mob

    def knock(self, letter, rt, tilt=None):
        """the option's letter lands on its pillar, a crack runs down it, it crumbles; the roof tilts."""
        h = self.hs
        i = KNOCK[letter]
        self.fallen.add(i)
        p = h.pillars[i]
        tag = self.badge(letter, color=C_BAD, size=26).move_to(p.drums[2]).set_z_index(12)
        crack = zigzag(p.drums.get_top() + DOWN * 0.1, p.drums.get_bottom() + UP * 0.15, n=7,
                       amp=0.07).set_z_index(11)
        self.sfx("pop", -8)
        self.play(FadeIn(tag, scale=1.6), Create(crack), run_time=rt * 0.3)
        self.sfx("wrong", -12)
        anims = h.rubble(i) + [FadeOut(crack), FadeOut(tag, shift=DOWN * 0.5),
                               self.standing.animate.set_value(self.standing.get_value() - 1)]
        if tilt is not None:
            ang, pivot = tilt
            anims.append(Rotate(h.roof, ang, about_point=pivot))
        self.play(*anims, run_time=rt * 0.7)

    def crash(self, rt):
        """one pillar left: the roof slides off it and crashes onto the trees."""
        h = self.hs
        piv = h.pillars[2].cap.get_top()
        self.play(Rotate(h.roof, 12 * DEGREES, about_point=piv), run_time=rt * 0.35, rate_func=rush_into)
        drop = h.roof.get_bottom()[1] - (h.base.get_top()[1] + 0.25)
        self.sfx("wrong", -6)
        self.play(h.roof.animate.shift(DOWN * drop * 0.75 + LEFT * 0.2).set_opacity(0.55),
                  *[t[1].animate.set_fill(C_DEAD) for t in h.trees],
                  self.count_row.animate.set_color(C_BAD), run_time=rt * 0.35, rate_func=rush_into)
        self.play(Wiggle(h.roof, rotation_angle=0.02 * TAU), run_time=rt * 0.3)

    def beat_knock(self, c, letter, marker, cause, tilt=None, crash=False):
        en, amh, col = CHIP[letter]
        self.swap_chip(self.head_chip(letter, en, amh, col), c.t(0.08))
        self.swap_cause(cause, c.t(0.1))
        c.until(self.at(c, marker))
        self.knock(letter, c.t(0.25), tilt)
        if crash:
            c.until(self.at(c, "ጣሪያው"))
            self.crash(min(1.6, c.left(0.9)))
        self.play(Indicate(self.hs.am_labels[KNOCK[letter]], color=C_BAD, scale_factor=1.15),
                  run_time=max(1 / 30, c.left(0.6)))

    def tilt(self, letter):
        h = self.hs
        if letter == "B":
            return 6 * DEGREES, h.roof[0].get_corner(DR)
        if letter == "C":
            return -3 * DEGREES, h.roof[0].get_bottom()
        return None

    # ------------------------------------------------------------------ collaboration rebuilds it
    def build_ring(self):
        ring = hand_ring(P["ring_r"], P["ring_s"]).move_to(P["panel"])
        self.ring = ring
        return ring

    def beat_join(self, c):
        ring = self.build_ring()
        chip = VGroup(lat("Collaborative management", 30, color=INK, weight=BOLD)).move_to(P["chip"])
        fit(chip, 6.4)
        self.swap_chip(chip, c.t(0.06))
        self.drop(self.cause, rt=c.t(0.05))
        self.cause = None
        self.play(self.count_row.animate.set_color(INK), run_time=0.2)
        self.add(ring[2])
        self.play(FadeIn(ring[2], scale=0.6), run_time=0.3)
        labels = VGroup()
        for k, (mk, (_, amh, col)) in enumerate(zip(("ገበሬዎች", "ሽማግሌዎች", "ወጣቶችና", "ባለሥልጣናት"), ROLES)):
            c.until(self.at(c, mk))
            a = PI / 2 - k * TAU / 8
            lbl = am(amh, 22, color=col, weight=BOLD)
            lbl.move_to(ring.get_center() + (P["ring_r"] + 0.45 + lbl.width / 3) * np.array([np.cos(a), np.sin(a), 0]))
            labels.add(lbl)
            self.sfx("pop", -12)
            self.play(FadeIn(ring[1][k], scale=0.4), FadeIn(ring[1][k + 4], scale=0.4), FadeIn(lbl),
                      run_time=min(0.45, c.t(0.06)))
        c.until(self.at(c, "አብረው"))
        self.sfx("sparkle", -12)
        self.play(Create(ring[0]), run_time=c.t(0.12))
        self.play(Indicate(ring[1], color=WHITE, scale_factor=1.08), run_time=max(1 / 30, c.left(0.6)))
        self.ring_labels = labels

    def raise_pillar(self, i, rt, beam=True):
        """the ring's quarter in pillar i's colour lights up and a flash runs to the pillar, which stands again."""
        h = self.hs
        col = PILLARS[i][2]
        arc = Arc(radius=P["ring_r"], start_angle=PI / 2 - i * PI / 2, angle=-PI / 2, color=col,
                  stroke_width=10).move_arc_center_to(self.ring.get_center()).set_z_index(3)
        anims = [Create(arc)]
        if i in self.fallen:
            self.fallen.discard(i)
            anims += [Restore(h.pillars[i]), h.am_labels[i].animate.set_opacity(1),
                      self.standing.animate.set_value(4 - len(self.fallen))]
        else:
            anims.append(Indicate(h.pillars[i], color=WHITE, scale_factor=1.05))
        if beam:
            ln = Line(arc.point_from_proportion(0.5), [h.xs[i], h.base.get_top()[1], 0], color=col, stroke_width=8)
            anims.append(ShowPassingFlash(ln, time_width=0.6))
        self.sfx("pop", -10)
        self.play(*anims, run_time=rt)
        return arc

    def beat_rebuild(self, c):
        h = self.hs
        lift = 0.45
        tgt = h.roof.saved_state.copy().shift(UP * lift)
        self.play(Transform(h.roof, tgt), run_time=c.t(0.08))
        arcs = VGroup()
        for i, mk in enumerate(("ይሳተፋል", "ግልጽ", "ተጠያቂ", "ጥቅሙም")):
            c.until(self.at(c, mk))
            arcs.add(self.raise_pillar(i, min(0.6, c.t(0.08))))
        c.until(self.at(c, "ጣሪያው"))
        self.sfx("sparkle", -8)
        self.play(Restore(h.roof), Restore(h.trees), run_time=min(0.6, c.t(0.08)), rate_func=rush_into)
        self.play(Flash(h.roof.get_top(), color=C_ACC, line_length=0.35, num_lines=14),
                  Indicate(self.count_row[1], color=C_GOOD, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))
        self.arcs = arcs

    # ------------------------------------------------------------------ TikTok: all three knocks in one cue
    def beat_tt_knock(self, c):
        causes = {"B": lambda: fewer_people(1.0), "C": lambda: few_rule(1.15), "D": lambda: banned_eia(0.62)}
        for letter, mk in (("B", "ቢ ተሳትፎን"), ("C", "ሲ ፍትሐዊነትን"), ("D", "ዲ ደግሞ")):
            c.until(self.at(c, mk))
            self.swap_cause(causes[letter](), 0.25)
            self.knock(letter, min(1.2, c.t(0.11)), self.tilt(letter))
        c.until(self.at(c, "ጣሪያው"))
        self.crash(min(1.6, c.left(0.85)))

    def beat_tt_join(self, c):
        ring = self.build_ring()
        h = self.hs
        self.drop(self.cause, rt=0.2)
        self.cause = None
        self.play(self.count_row.animate.set_color(INK), FadeIn(ring[2], scale=0.6),
                  LaggedStart(*[FadeIn(p, scale=0.4) for p in ring[1]], lag_ratio=0.08), run_time=c.t(0.2))
        self.play(Create(ring[0]), Transform(h.roof, h.roof.saved_state.copy().shift(UP * 0.4)), run_time=c.t(0.1))
        c.until(self.at(c, "አራቱንም"))
        for i in range(4):
            self.raise_pillar(i, min(0.4, c.t(0.06)), beam=True)
        self.sfx("sparkle", -8)
        self.play(Restore(h.roof), Restore(h.trees), run_time=0.4, rate_func=rush_into)
        self.play(Flash(h.roof.get_top(), color=C_ACC, line_length=0.3, num_lines=12),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        words = VGroup(*[lat(en, 28 if not PORTRAIT else 24, color=col, weight=BOLD) for en, _, col in PILLARS])
        words.arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            words.arrange_in_grid(2, 2, buff=(0.4, 0.2))
        l1 = VGroup(lat("Good governance =", 30, color=C_ROOF_INK, weight=BOLD), words).arrange(DOWN, buff=0.2)
        l2 = VGroup(am("ሰውን የሚያሳትፍ + ግልጽ የሆነ", 32, color=INK, weight=BOLD), check_mark(r=0.2)
                    ).arrange(RIGHT, buff=0.25)
        l3 = VGroup(am("የሚቀንስ · ጥቂቶችን የሚያነግሥ · የሚከለክል", 26, color=DIM), x_mark(r=0.16)
                    ).arrange(RIGHT, buff=0.25)
        g = self.card("የፈተና ምክር", [l1, l2, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "መልካም"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ሰውን"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ምረጡ"))
        self.play(FadeIn(content[3], shift=UP * 0.2), run_time=0.4)
        self.play(Indicate(content[2], color=C_GOOD, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))


C_ROOF_INK = "#C7D2FE"
VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": [am("ተሳትፎ ይወድቃል", 24 if not PORTRAIT else 22, color=C_PART, weight=BOLD)],
       "C": [am("ፍትሐዊነት ይሰበራል", 24 if not PORTRAIT else 22, color=C_EQ, weight=BOLD)],
       "D": [am("ግልጽነት ይጠፋል", 24 if not PORTRAIT else 22, color=C_TRANS, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("good", "governance"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            c.until(self.at(c, "መልካም"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("optAB") as c:
            self.opt_rows_in(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.opt_rows_in(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("eia") as c:
            self.clear(c.t(0.05))
            self.beat_eia(c)
        with self.cue("eia_ban") as c:
            self.beat_eia_ban(c)
        with self.cue("house") as c:
            self.clear(c.t(0.05))
            self.beat_house(c)
        with self.cue("knock_b") as c:
            self.beat_knock(c, "B", "የተሳትፎ ምሰሶው", fewer_people(1.25 if not PORTRAIT else 1.0), self.tilt("B"))
        with self.cue("knock_c") as c:
            self.beat_knock(c, "C", "የፍትሐዊነት", few_rule(1.35 if not PORTRAIT else 1.1), self.tilt("C"))
        with self.cue("knock_d") as c:
            self.beat_knock(c, "D", "የግልጽነት", banned_eia(0.8 if not PORTRAIT else 0.65), crash=True)
        with self.cue("join") as c:
            self.beat_join(c)
        with self.cue("rebuild") as c:
            self.beat_rebuild(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Good governance = 4 ምሰሶዎች",
                                "B · C · D → ምሰሶ ያፈርሳሉ",
                                "Collaborative → ሁሉም ይቆማሉ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "ባህላዊ የግጭት አፈታት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("good", "governance"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            c.until(self.at(c, "መልካም"))
            self.play(Indicate(self.q_hl, color=C_ACCENT, scale_factor=1.15), run_time=c.t(0.1))
            self.sfx("pop", -12)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(1 / 30, c.left(0.8)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("house") as c:
            self.clear(c.t(0.05))
            self.beat_house(c)
        with self.cue("tt_knock") as c:
            self.beat_tt_knock(c)
        with self.cue("tt_join") as c:
            self.beat_tt_join(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
