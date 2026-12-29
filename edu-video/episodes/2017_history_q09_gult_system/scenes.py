"""2017 E.C. History · Question 9 — why the Christian kingdom adopted the gult system after the restoration:
it helped to effectively administer the large territories (A).

No key is published for this paper; answer determined independently (see question.md).
What the animation shows:
    * hook: the king's crown over a gult scroll; a wheat sheaf "more production?" and a plain "?" "or another
      purpose?" side by side (nothing coloured, no option singled out).
    * the trap: option C — "land" sounds like "production", but gult was collecting tribute, not farming.
    * EMPIRE: a small kingdom core (1270) grows into a large territory under Amde Tsiyon (live year readout
      1270 → 1344); provinces appear as it grows; a salary bag is stamped "none" and dashed lines to the far
      provinces carry a "?".
    * GRANT: "gult = the right to collect tribute from an area"; the king sends gult scrolls to a governor, a
      soldier and a church; tribute coins rise from the villages to each gult holder.
    * SERVICE: blue arrows back up to the king: they govern, raise troops, stay loyal.
    * RIST: two layers — the peasant's rist field stays (✓), the orange gult layer sits on top of it and only
      collects tribute.
    * CONTROL: the big map again, a gult scroll at every province and blue control lines to the crown.
Colours: king/crown gold, territory teal, gult (tribute right) orange, tribute coins yellow, rist (peasant land)
lime, service/control blue, church violet, production (trap) pink; wrong red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_CHURCH, C_COIN, C_GULT, C_KING, C_LAND, C_PROD, C_RIST, C_SERV, church, coin,  # noqa: E402
                        coins, crown, field, hut, kingdom_shape, person, royal, salary_bag, scroll, soldier, wheat)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [(r"Gult", C_GULT), (r"Rist", C_RIST), (r"ጉልት", C_GULT)]

GREY = "#94A3B8"
# province positions inside the kingdom shape, as fractions of its inner half-width / half-height
DOTS = [(0.62, 0.42), (-0.6, 0.5), (0.05, 0.78), (-0.3, -0.7), (0.5, -0.55), (-0.82, -0.12), (0.84, -0.02),
        (-0.05, -0.2), (0.28, 0.25)]


def label2(a, e, color, sa=28, se=20, buff=0.06):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


def plate(m, color="#0B0E13", op=0.85):
    return VGroup(BackgroundRectangle(m, color=color, fill_opacity=op, buff=0.08), m)


def stamp(r=0.3, size=30):
    return VGroup(x_mark(r=r), am("የለም!", size, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.15)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def hold(self, c, frac):
        t = frac * (c.dur - c.elapsed)
        if t > 1 / 15:
            self.wait(t)

    def set_onsets(self, c, markers):
        """the detector finds one onset per cue: lock the kit's per-phrase beats to the narrator's words."""
        c.onsets = [self.at(c, m) for m in markers]

    def live(self, label, tracker, color, size=28):
        """'<label> 1270' with a live integer (no thousands comma) from a ValueTracker."""
        lab = am(label, size, color=color, weight=BOLD)
        num = DecimalNumber(tracker.get_value(), num_decimal_places=0, group_with_commas=False,
                            font_size=round(size * 1.7), color=color)
        num.next_to(lab, RIGHT, buff=0.2)

        def upd(m):
            m.set_value(tracker.get_value())
            m.next_to(lab, RIGHT, buff=0.2)
            for s in m.get_family():
                s.set_z_index(20)
        num.add_updater(upd)
        g = VGroup(lab, num).set_z_index(20)
        g.num = num
        return g

    # ------------------------------------------------------------------ the kingdom map
    def build_map(self, s, center):
        blob = kingdom_shape(s).move_to(center)
        ctr = blob.get_center()
        dots = VGroup(*[Dot(ctr + np.array([fx * 1.0 * s, fy * 0.76 * s, 0]), radius=0.08 + 0.015 * s,
                            color="#E2E8F0").set_z_index(4) for fx, fy in DOTS])
        cr = crown(0.28 * s).move_to(ctr).set_z_index(6)
        return blob, dots, cr

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            sc = scroll(1.5).move_to([L["cx"], 2.75, 0])
            cr = crown(1.2).next_to(sc, UP, buff=0.15)
            sc_l = label2("የጉልት ሥርዓት", "the Gult system", C_GULT, 30, 20).next_to(sc, DOWN, buff=0.25)
            wh = wheat(1.5).move_to([-2.0, -0.65, 0])
            q = lat("?", 120, color=C_ACC, weight=BOLD).move_to([1.35, -0.65, 0])
            fs, es = 26, 18
        else:
            sc = scroll(1.7).move_to([0, 0.75, 0])
            cr = crown(1.3).next_to(sc, UP, buff=0.15)
            sc_l = label2("የጉልት ሥርዓት", "the Gult system", C_GULT, 30, 20).next_to(sc, DOWN, buff=0.25)
            wh = wheat(1.9).move_to([-4.4, 0.75, 0])
            q = lat("?", 150, color=C_ACC, weight=BOLD).move_to([4.4, 0.75, 0])
            fs, es = 30, 20
        wh_l = label2("ለበለጠ ምርት?", "more production?", INK, fs, es).next_to(wh, DOWN, buff=0.3)
        q_l = label2("ወይስ ለሌላ ዓላማ?", "or another purpose?", INK, fs, es).next_to(q, DOWN, buff=0.3)
        q_l.match_y(wh_l)
        self.sfx("whoosh", -8)
        self.play(FadeIn(cr, shift=DOWN * 0.3), run_time=min(0.6, c.t(0.06)))
        c.until(self.at(c, "የጉልት"))
        self.sfx("pop", -10)
        self.play(FadeIn(sc, shift=UP * 0.2), FadeIn(sc_l), run_time=0.5)
        c.until(self.at(c, "ለበለጠ"))
        self.sfx("pop", -10)
        self.play(FadeIn(wh, shift=UP * 0.2), FadeIn(wh_l), run_time=0.45)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.5), FadeIn(q_l), run_time=0.4)
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(cr, sc, sc_l, wh, wh_l, q, q_l)

    # ------------------------------------------------------------------ question card
    def show_opts(self, c, pairs):
        for i, mk in pairs:
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.35, c.left(0.3)))
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        C_ = self.opts[2]
        c.until(self.at(c, "ሲ ነው"))
        self.play(C_[0].animate.set_stroke(C_PROD, width=5), run_time=0.35)
        c.until(self.at(c, "መሬት"))
        chip1 = self.row_chip(2, [wheat(0.42), am("መሬት → ምርት?", 24, color=C_PROD, weight=BOLD)],
                              color=C_PROD, cover=0.0 if not PORTRAIT else 0.45)
        self.sfx("pop", -10)
        self.play(C_.animate.set_opacity(0.6), FadeIn(chip1, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(2, [coin(0.75), am("ጉልት = ግብር መሰብሰብ", 24, color=C_GULT, weight=BOLD)],
                              color=C_GULT, cover=0.0 if not PORTRAIT else 0.45)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=0.45)
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ the kingdom grows (1270 → 1344)
    def beat_empire(self, c):
        self.clear(c.t(0.05))
        blob, dots, cr = self.build_map(2.3, [-2.4, 0.5, 0])
        ctr = blob.get_center()
        blob.scale(0.3)
        self.yr = ValueTracker(1270)
        ro = self.live("ዓመት", self.yr, INK, 26)
        ro.add(lat("AD", 20, color=DIM).next_to(ro, RIGHT, buff=0.12))
        ro.move_to([4.3, 3.05, 0])
        core_l = lat("1270", 22, color=C_LAND, weight=BOLD).next_to(blob, DOWN, buff=0.12)
        self.play(DrawBorderThenFill(blob), FadeIn(cr, scale=0.6), FadeIn(ro), FadeIn(core_l), run_time=c.t(0.09))
        c.until(self.at(c, "በዐምደ"))
        amde = label2("ዐምደ ጽዮን", "Amde Tsiyon · 1314–1344", C_KING, 30, 20).move_to([4.3, 2.0, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(amde, shift=DOWN * 0.15), run_time=0.4)
        c.until(self.at(c, "ግዛቱ"))
        t_end = self.at(c, "ደሞዝ") - 0.15
        rt = max(1.0, t_end - c.elapsed)
        order = sorted(range(len(dots)), key=lambda k: np.linalg.norm(dots[k].get_center() - ctr))
        grow_l = label2("ግዛቱ ሰፋ", "the kingdom expands", C_LAND, 28, 18).move_to([-2.4, -2.2, 0])
        self.sfx("whoosh", -10)
        self.play(blob.animate.scale(1 / 0.3), self.yr.animate.set_value(1344), FadeOut(core_l),
                  LaggedStart(*[FadeIn(dots[k], scale=0.4) for k in order], lag_ratio=0.35),
                  run_time=rt, rate_func=smooth)
        self.play(FadeIn(grow_l, shift=UP * 0.15), run_time=0.3)
        self.year_ro = ro
        c.until(self.at(c, "ደሞዝ"))
        bag = salary_bag(1.2).move_to([4.3, 0.35, 0])
        bag_l = label2("ደሞዝ", "salaries", "#FBBF24", 26, 18).next_to(bag, DOWN, buff=0.2)
        self.sfx("pop", -10)
        self.play(FadeIn(bag, shift=UP * 0.2), FadeIn(bag_l), run_time=0.4)
        c.until(self.at(c, "አልነበሩም") - 0.2)
        st = plate(stamp(0.26, 28)).next_to(bag, RIGHT, buff=0.15).rotate(0.12).set_z_index(12)
        far = [dots[k] for k in order[-4:]]
        lines = VGroup(*[DashedLine(cr.get_center(), d.get_center(), color=DIM, stroke_width=3, dash_length=0.1,
                                    buff=0.25) for d in far])
        qm = lat("?", 60, color=C_ACC, weight=BOLD).move_to(far[0].get_center() + UR * 0.35).set_z_index(8)
        self.sfx("thud", -8)
        self.play(FadeIn(st, scale=1.6), run_time=0.35)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.2), FadeIn(qm, scale=0.5),
                  run_time=max(0.3, min(0.8, c.left(0.6))))
        self.play(Wiggle(qm), run_time=max(1 / 30, c.left(0.7)))
        ro[1].clear_updaters()

    # ------------------------------------------------------------------ the king grants gult
    def build_court(self):
        king = royal(1.1).move_to([0, 2.15, 0])
        king_l = label2("ንጉሥ", "king", C_KING, 26, 18).next_to(king, LEFT, buff=0.35)
        gov = person(1.05, GREY).move_to([-4.3, -0.25, 0])
        sol = soldier(1.05, GREY).move_to([0, -0.25, 0])
        chu = church(1.0).move_to([4.3, -0.2, 0])
        holders = VGroup(gov, sol, chu)
        names = [("አገረ ገዥ", "governor"), ("ወታደር", "soldier"), ("ቤተ ክርስቲያን", "church")]
        h_l = VGroup(*[label2(a, e, INK, 22, 16, 0.02).move_to([h.get_x(), -1.05, 0]) for (a, e), h in
                       zip(names, holders)])
        huts = VGroup()
        for h in holders:
            for dx in (-0.6, 0.6):
                huts.add(hut(0.55).move_to([h.get_x() + dx, -2.0, 0]))
        return king, king_l, holders, h_l, huts

    def beat_grant(self, c):
        self.clear(c.t(0.05))
        d = VGroup(am("ጉልት", 34, color=C_GULT, weight=BOLD), lat("=", 30, color=DIM),
                   am("ከአንድ አካባቢ ግብር የመሰብሰብ መብት", 30, color=INK, weight=BOLD),
                   lat("· right to collect tribute", 22, color=DIM)).arrange(RIGHT, buff=0.2)
        fit(d, 12.4).move_to([0, 3.45, 0])
        king, king_l, holders, h_l, huts = self.build_court()
        self.play(FadeIn(d[0], shift=DOWN * 0.15), FadeIn(d[1]), run_time=c.t(0.05))
        self.play(Write(d[2]), FadeIn(d[3]), run_time=c.t(0.2))
        self.play(FadeIn(king, shift=DOWN * 0.2), FadeIn(king_l), LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in holders],
                                                                            lag_ratio=0.2),
                  FadeIn(h_l), LaggedStart(*[FadeIn(h) for h in huts], lag_ratio=0.1), run_time=c.t(0.1))
        c.until(self.at(c, "ንጉሡ"))
        scrolls = VGroup(*[scroll(0.38, text="").move_to(king) for _ in holders])
        self.add(scrolls)
        self.sfx("whoosh", -10)
        self.play(*[sc.animate.move_to(h.get_corner(UR) + RIGHT * 0.42 + DOWN * 0.1) for sc, h in zip(scrolls, holders)],
                  holders[0].animate.set_color(C_GULT), holders[1][1].animate.set_color(C_GULT), run_time=0.8)
        self.play(*[Flash(sc, color=C_GULT, line_length=0.2, num_lines=10, flash_radius=0.35) for sc in scrolls],
                  run_time=0.4)
        # tribute: coins rise from the villages to each gult holder
        cs = VGroup(*[coin(0.6).move_to(h.get_top()).set_z_index(7) for h in huts])
        tgt = [holders[k // 2].get_bottom() + DOWN * 0.05 for k in range(len(huts))]
        tri_l = am("ግብር ↑", 24, color=C_COIN, weight=BOLD).move_to([-6.2, -1.55, 0])
        self.sfx("ding", -12)
        self.play(LaggedStart(*[FadeIn(cc, shift=UP * 0.2) for cc in cs], lag_ratio=0.08), FadeIn(tri_l), run_time=0.45)
        self.play(*[cc.animate.move_to(t).scale(0.6) for cc, t in zip(cs, tgt)],
                  run_time=max(0.4, min(1.0, c.left(0.6))))
        self.play(FadeOut(cs), run_time=max(1 / 30, min(0.3, c.left(0.6))))
        self.hold(c, 0.8)
        self.court = (king, king_l, holders, h_l, huts, scrolls, d, tri_l)

    # ------------------------------------------------------------------ service back to the king
    def beat_service(self, c):
        king, king_l, holders, h_l, huts, scrolls, d, tri_l = self.court
        self.play(FadeOut(d), run_time=c.t(0.04))
        arrs = VGroup()
        for h in holders:
            st = h.get_top() + UP * 0.12
            en = king.get_bottom() + UP * 0.25 + RIGHT * np.sign(h.get_x()) * 0.45
            arrs.add(CurvedArrow(st, en, angle=-0.35 * np.sign(h.get_x()), color=C_SERV, stroke_width=5,
                                 tip_length=0.2) if abs(h.get_x()) > 0.1 else
                     Arrow(st, king.get_bottom() + DOWN * 0.05, color=C_SERV, stroke_width=5, buff=0,
                           max_tip_length_to_length_ratio=0.2))
        head = am("በምትኩ · in return", 26, color=C_SERV, weight=BOLD).move_to([3.9, 3.5, 0])
        items = [("ያስተዳድራሉ", "govern"), ("ወታደር ያዘጋጃሉ", "troops"), ("ታማኝ ይሆናሉ", "loyalty")]
        chips = VGroup()
        for k, (a, e) in enumerate(items):
            t = VGroup(am(a, 24, color=INK, weight=BOLD), lat(e, 18, color=C_SERV)).arrange(RIGHT, buff=0.15)
            chips.add(pill_box(t, C_SERV).move_to([3.9, 2.85 - 0.62 * k, 0]))
        self.sfx("pop", -12)
        self.play(FadeIn(head, shift=DOWN * 0.15), LaggedStart(*[Create(a) for a in arrs], lag_ratio=0.2),
                  run_time=c.t(0.14))
        for k, mk in enumerate(("ያስተዳድራሉ", "ወታደር", "ታማኝ")):
            c.until(self.at(c, mk) - 0.1)
            self.sfx("pop", -12)
            self.play(FadeIn(chips[k], shift=LEFT * 0.2), Indicate(arrs[k], color=WHITE, scale_factor=1),
                      run_time=0.45)
        self.play(Flash(king, color=C_KING, line_length=0.3, num_lines=12, flash_radius=0.75),
                  run_time=max(1 / 30, min(0.6, c.left(0.6))))
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ rist below, gult on top
    def beat_rist(self, c):
        self.clear(c.t(0.05))
        fl = field(1.0, w=6.4, h=1.5).move_to([-1.6, -1.15, 0])
        farmer = person(0.95, C_RIST).move_to(fl.get_center() + LEFT * 1.4 + UP * 0.25)
        hh = hut(0.8).move_to(fl.get_center() + RIGHT * 1.6 + UP * 0.3)
        r_l = VGroup(am("ርስት · Rist", 34, color=C_RIST, weight=BOLD),
                     am("የገበሬው የውርስ መሬት", 24, color=INK, weight=BOLD),
                     lat("the peasant's inherited land", 18, color=DIM)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        r_l.move_to([4.6, -1.15, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(fl, shift=UP * 0.2), FadeIn(farmer), FadeIn(hh), run_time=c.t(0.1))
        self.play(FadeIn(r_l, shift=LEFT * 0.2), run_time=c.t(0.08))
        c.until(self.at(c, "ጉልት"))
        top = field(1.0, w=6.4, h=1.5, color=C_GULT).move_to([-1.6, 1.55, 0])
        top[0].set_fill(C_GULT, opacity=0.18)
        top[1].set_opacity(0)
        holder = person(0.95, C_GULT).move_to(top.get_center() + UP * 0.25)
        sc = scroll(0.36, text="").next_to(holder, RIGHT, buff=0.1)
        g_l = VGroup(am("ጉልት · Gult", 34, color=C_GULT, weight=BOLD),
                     am("ግብር የመሰብሰብ መብት", 24, color=INK, weight=BOLD),
                     lat("a right to tribute, not to the land", 18, color=DIM)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        g_l.move_to([4.6, 1.55, 0]).align_to(r_l, LEFT)
        layer = VGroup(top[0], holder, sc)
        self.sfx("whoosh", -10)
        self.play(FadeIn(layer, shift=DOWN * 1.2), FadeIn(g_l, shift=LEFT * 0.2), run_time=0.6)
        c.until(self.at(c, "አያፈርስም") - 0.1)
        ok = VGroup(check_mark(r=0.22), am("ርስቱ ይቀራል", 24, color=C_RIST, weight=BOLD)).arrange(RIGHT, buff=0.15)
        ok = plate(ok).next_to(fl, DOWN, buff=0.12).set_z_index(8)
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.8), Indicate(fl, color=C_RIST, scale_factor=1), run_time=0.5)
        c.until(self.at(c, "በላዩ"))
        cs = VGroup(*[coin(0.6).move_to(fl.get_center() + RIGHT * dx + UP * 0.1).set_z_index(7)
                      for dx in (-2.2, -0.4, 0.6, 2.3)])
        arr = Arrow(fl.get_top() + LEFT * 3.3 + DOWN * 0.1, top.get_bottom() + LEFT * 3.3, color=C_COIN, buff=0.05,
                    stroke_width=5, max_tip_length_to_length_ratio=0.25)
        arr_l = am("ግብር", 22, color=C_COIN, weight=BOLD).next_to(arr, LEFT, buff=0.12)
        self.sfx("pop", -12)
        self.play(FadeIn(cs, shift=UP * 0.2), GrowArrow(arr), FadeIn(arr_l), run_time=0.4)
        self.play(*[cc.animate.move_to(holder.get_bottom() + DOWN * 0.1).scale(0.6) for cc in cs],
                  run_time=max(0.4, min(1.0, c.left(0.6))))
        self.play(FadeOut(cs), run_time=max(1 / 30, min(0.3, c.left(0.5))))
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ control of the far provinces
    def beat_control(self, c):
        self.clear(c.t(0.06))
        blob, dots, cr = self.build_map(2.3, [-2.4, 0.5, 0])
        ro = VGroup(am("ዓመት", 26, color=INK, weight=BOLD), lat("1344", 44, color=INK),
                    lat("AD", 20, color=DIM)).arrange(RIGHT, buff=0.15).move_to([4.3, 3.05, 0])
        self.play(FadeIn(blob), FadeIn(dots), FadeIn(cr), FadeIn(ro), run_time=c.t(0.08))
        scs = VGroup(*[scroll(0.3, text="").move_to(d).set_z_index(5) for d in dots])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(s, scale=0.4) for s in scs], lag_ratio=0.1), FadeOut(dots), run_time=c.t(0.16))
        c.until(self.at(c, "ሩቅ"))
        lines = VGroup(*[Line(cr.get_center(), s.get_center(), color=C_SERV, stroke_width=4, buff=0.3)
                         for s in scs]).set_z_index(3)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.1), run_time=c.t(0.2))
        c.until(self.at(c, "ቁጥጥር"))
        res = VGroup(am("በንጉሡ ቁጥጥር ሥር", 30, color=C_SERV, weight=BOLD),
                     am("ሰፊው ግዛት ተዳደረ", 30, color=INK, weight=BOLD)).arrange(DOWN, buff=0.15)
        res = plate(res).move_to([4.3, 0.6, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), Indicate(blob, color=C_LAND, scale_factor=1), run_time=0.6)
        self.play(Circumscribe(res, color=C_SERV), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ TikTok: big land, no salaries → gult
    def beat_tt_gult(self, c):
        blob, dots, cr = self.build_map(1.35, [L["cx"], 3.45, 0])
        ctr = blob.get_center()
        blob.scale(0.35)
        grow_l = am("ሰፊ ግዛት", 28, color=C_LAND, weight=BOLD).next_to(ctr, DOWN, buff=1.25)
        self.play(DrawBorderThenFill(blob), FadeIn(cr, scale=0.6), run_time=c.t(0.06))
        self.play(blob.animate.scale(1 / 0.35), LaggedStart(*[FadeIn(d, scale=0.4) for d in dots], lag_ratio=0.3),
                  FadeIn(grow_l), run_time=max(0.6, self.at(c, "ደሞዝ") - 0.1 - c.elapsed))
        bag = salary_bag(0.95).move_to([L["cx"] - 1.0, 1.0, 0])
        bag_l = am("ደሞዝ", 28, color="#FBBF24", weight=BOLD).next_to(bag, RIGHT, buff=0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(bag, shift=UP * 0.2), FadeIn(bag_l), run_time=0.35)
        c.until(self.at(c, "አልነበረም") - 0.2)
        st = plate(stamp(0.24, 26)).next_to(bag_l, RIGHT, buff=0.2).rotate(0.12).set_z_index(12)
        self.sfx("thud", -8)
        self.play(FadeIn(st, scale=1.6), run_time=0.35)
        c.until(self.at(c, "ስለዚህ"))
        king = royal(1.2).move_to([-2.2, -0.65, 0])
        king_l = am("ንጉሥ", 24, color=C_KING, weight=BOLD).next_to(king, DOWN, buff=0.15)
        gov = person(1.15, GREY).move_to([1.5, -0.65, 0])
        gov_l = am("አገረ ገዥ", 24, color=INK, weight=BOLD).next_to(gov, DOWN, buff=0.15)
        self.play(FadeIn(king, shift=UP * 0.2), FadeIn(king_l), FadeIn(gov, shift=UP * 0.2), FadeIn(gov_l),
                  run_time=0.4)
        c.until(self.at(c, "በአገልግሎት"))
        back = CurvedArrow(gov.get_bottom() + DOWN * 0.55, king.get_bottom() + DOWN * 0.55 + RIGHT * 0.3, angle=-1.0,
                           color=C_SERV, stroke_width=5, tip_length=0.2)
        back_l = am("አገልግሎት", 24, color=C_SERV, weight=BOLD).next_to(back, DOWN, buff=0.05)
        self.sfx("pop", -12)
        self.play(Create(back), FadeIn(back_l), run_time=0.5)
        c.until(self.at(c, "ጉልት ሰጠ") - 0.2)
        sc = scroll(0.75).move_to(king.get_right() + RIGHT * 0.3 + UP * 0.6)
        tgt = gov.get_left() + LEFT * 0.55 + UP * 0.6
        self.add(sc)
        self.sfx("whoosh", -10)
        self.play(sc.animate.move_to(tgt), gov.animate.set_color(C_GULT), run_time=0.6)
        self.play(Flash(sc, color=C_GULT, line_length=0.25, num_lines=12, flash_radius=0.55),
                  run_time=max(1 / 30, min(0.5, c.left(0.6))))
        self.hold(c, 0.8)

    # ------------------------------------------------------------------ tip
    def tip_card(self, c):
        f = 34
        r1 = VGroup(coins(0.75), am("ጉልት (Gult) = ግብር የመሰብሰብ መብት", f, color=C_GULT, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        r2 = VGroup(field(0.42, w=1.8, h=1.0), am("ርስት (Rist) = የመሬት ውርስ መብት", f, color=C_RIST, weight=BOLD)
                    ).arrange(RIGHT, buff=0.3)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        note = am("ሁለቱን አትደባልቁ!", 30, color=C_ACC, weight=BOLD)
        g = self.card("የፈተና ምክር", [rows, note])
        box, content = g
        for m in (r1, r2, note):
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ጉልት፣") - 0.1)
        self.sfx("pop", -12)
        self.play(r1.animate.set_opacity(1), run_time=0.4)
        c.until(self.at(c, "ርስት ደግሞ") - 0.1)
        self.sfx("pop", -12)
        self.play(r2.animate.set_opacity(1), run_time=0.4)
        self.play(note.animate.set_opacity(1), run_time=max(1 / 30, min(0.4, c.left(0.4))))
        self.play(Circumscribe(rows, color=C_ACC), run_time=max(1 / 30, c.left(0.7)))


def pill_box(t, color, fill=BG):
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.24, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": "ግብር ከፋዮች ነበሩ", "C": "ግብር እንጂ ምርት አይደለም", "D": "ርስትን አላፈረሰም"}
WHY_MARKS = ("ባለ ርስቶቹ", "ጉልት ግብር", "ርስትንም")
RECAP = ["ግዛቱ ሰፋ (1270 →)", "→ ንጉሡ ጉልት ሰጠ (Gult)", "→ ሰፊውን ግዛት አስተዳደረ · A"]


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("Gult", "restoration"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "የክርስቲያን"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "ከተሃድሶው"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.show_opts(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("opts2", subtitle=False) as c:
            self.show_opts(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.drop(getattr(self, "not_box", None), rt=0.2)
            self.beat_trap(c)
        with self.cue("empire") as c:
            self.beat_empire(c)
        with self.cue("grant") as c:
            self.beat_grant(c)
        with self.cue("service") as c:
            self.beat_service(c)
        with self.cue("rist") as c:
            self.beat_rist(c)
        with self.cue("control") as c:
            self.beat_control(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.set_onsets(c, WHY_MARKS)
            self.beat_why_wrong(c, WHY, cover=0.5)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ግዛቱ", "ንጉሡ", "ሰፊውን"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "የሙስሊም ሱልጣኔቶች ግንኙነት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("Gult", "restoration"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "የጉልት"))
            self.play(Circumscribe(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC), run_time=c.t(0.1))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_gult") as c:
            self.clear(c.t(0.04))
            self.beat_tt_gult(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.set_onsets(c, WHY_MARKS)
            self.beat_why_wrong(c, WHY, cover=0.55)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
