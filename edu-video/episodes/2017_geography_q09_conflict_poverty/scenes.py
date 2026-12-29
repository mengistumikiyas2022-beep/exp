"""2017 E.C. Geography · Question 9 — the link between conflict and poverty: they are inseparable (D).

No key is published for this paper; answer determined independently (see question.md). "Inseparable" is taught as
"each feeds the other, they travel together" (a two-way, mutually reinforcing link), never as "one cannot exist
without the other".
What the animation shows:
    * HOOK: a conflict disc and a poverty disc; the arrow conflict → poverty grows, then a dashed ghost arrow back
      with a big "?" — "one arrow or two?" (neither option marked).
    * TRAP: option C is boxed; its chip first agrees ("conflict → poverty ✓ true") then asks about the way back.
    * ARROW 1 (conflict → poverty): five cards land one by one — a farm burns, a road cracks, a school is crossed
      out, people walk away, the budget coin slides into a soldier's helmet; the poverty meter rises with each hit.
    * ARROW 2 (poverty → conflict): a second arrow runs back; jobless youth, two herders around a shrinking water
      point (live readout 100 % → 30 %, a clash pops between them), a grievance face; the conflict meter rises.
    * CYCLE: the two straight arrows bend into one loop; a spark runs round it, a live round counter ticks 1-2-3 and
      both discs grow every round — "vicious cycle".
    * INSEPARABLE: each arc flashes in turn (each feeds the other), a violet band ties the loop and the whole loop
      travels together.
    * WHY: A and B state the reverse arrows; C's single arrow is crossed and replaced by the two-way pair.
Colours: conflict red · poverty amber · cycle / inseparable violet · one-way trap slate · option key words peach;
correct yellow, wrong red marks from the kit.
The trap, arrow, cycle, inseparable, why and tip beats appear only in the 16:9 cut (landscape layout only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_CON, C_KEY, C_LOOP, C_ONE, C_POV, clash, coin, crack, displaced, farm, flame,  # noqa: E402
                        grievance, helmet, herders, jobless, node, road, school)

Q = json.loads((HERE / "script.json").read_text())["question"]

_vs.SUB_COLOURS += [(r"[Cc]onflict trap", C_LOOP), (r"vicious cycle", C_LOOP), (r"[Ii]nseparable", C_LOOP),
                    (r"one way link", C_ONE), (r"\bconflict\b", C_CON), (r"\bpoverty\b", C_POV),
                    (r"grievance", C_POV)]


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(text):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in text)


def txt(text, size, color=INK, weight=BOLD):
    return (am if is_am(text) else lat)(text, size, color=color, weight=weight)


def row_of(parts, size, buff=0.14):
    """mixed Amharic / Latin pieces: (text, colour) tuples or ready mobjects, left → right."""
    items = [p if isinstance(p, Mobject) else txt(p[0], size, p[1]) for p in parts]
    return VGroup(*items).arrange(RIGHT, buff=buff)


def tag(text, color, size=24, fg=BG):
    t = txt(text, size, fg)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.2, fill_color=color,
                           fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def two_way(w=0.7, c1=C_CON, c2=C_POV, sw=5):
    """the two-way pair ⇄ drawn with arrows (no font glyph needed)."""
    a = Arrow(LEFT * w / 2, RIGHT * w / 2, buff=0, color=c1, stroke_width=sw, tip_length=0.14,
              max_tip_length_to_length_ratio=0.45).shift(UP * 0.08)
    b = Arrow(RIGHT * w / 2, LEFT * w / 2, buff=0, color=c2, stroke_width=sw, tip_length=0.14,
              max_tip_length_to_length_ratio=0.45).shift(DOWN * 0.08)
    return VGroup(a, b)


def one_way(w=0.7, c=C_ONE, sw=5):
    return Arrow(LEFT * w / 2, RIGHT * w / 2, buff=0, color=c, stroke_width=sw, tip_length=0.14,
                 max_tip_length_to_length_ratio=0.45)


def label2(a, e, color, sa=30, se=20, buff=0.04):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


def make_node(kind, r):
    g = node(kind, 1.0, r=r)
    word, eng = ("ግጭት", "conflict") if kind == "conflict" else ("ድህነት", "poverty")
    col = C_CON if kind == "conflict" else C_POV
    g.lab = label2(word, eng, col, 32 if r > 0.6 else 28, 20 if r > 0.6 else 18)
    return g


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def set_onsets(self, c, markers):
        """the detector finds one onset per cue: lock the kit's per-phrase beats to the narrator's words."""
        c.onsets = [self.at(c, m) for m in markers]

    def pulse(self, n, color, rt=0.5, k=1.12):
        """grow a node and flash its ring (Indicate would paint the whole disc one colour)."""
        return [n.animate(rate_func=there_and_back, run_time=rt).scale(k),
                Flash(n[0], color=color, line_length=0.25, num_lines=12, flash_radius=n[0].width / 2 + 0.15,
                      run_time=rt)]

    def wait_rest(self, c, frac=0.3):
        self.wait(max(1 / 30, c.left(frac)))

    def header(self, parts, y=None, size=40):
        h = row_of(parts, size, buff=0.2)
        fit(h)
        return h.move_to(P(L["cx"], (4.6 if PORTRAIT else 3.3) if y is None else y))

    # ------------------------------------------------------------------ hook: one arrow or two?
    def beat_hook(self, c):
        r = 0.85 if PORTRAIT else 0.95
        a, b = make_node("conflict", r), make_node("poverty", r)
        if PORTRAIT:
            a.move_to(P(L["cx"] + 0.6, 2.9))
            b.move_to(P(L["cx"] + 0.6, -0.6))
            a.lab.next_to(a, LEFT, buff=0.3)
            b.lab.next_to(b, LEFT, buff=0.3)
            fwd = Arrow(a.get_bottom() + RIGHT * 0.4, b.get_top() + RIGHT * 0.4, buff=0.12, color=C_CON,
                        stroke_width=9)
            back = DashedVMobject(Arrow(b.get_top() + LEFT * 0.4, a.get_bottom() + LEFT * 0.4, buff=0.12,
                                        color=C_POV, stroke_width=7), num_dashes=10)
            qm = lat("?", 96, color=C_ACC, weight=BOLD).next_to(back, LEFT, buff=0.35)
            title = VGroup(am("አንድ ቀስት", 52, weight=BOLD),
                           VGroup(am("ወይስ ሁለት", 52, weight=BOLD), lat("?", 60, color=C_ACC, weight=BOLD)
                                  ).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.15)
            title.move_to(P(L["cx"], 5.2))
        else:
            a.move_to(P(-3.7, 0.2))
            b.move_to(P(3.7, 0.2))
            a.lab.next_to(a, DOWN, buff=0.2)
            b.lab.next_to(b, DOWN, buff=0.2)
            fwd = Arrow(a.get_right() + UP * 0.35, b.get_left() + UP * 0.35, buff=0.15, color=C_CON, stroke_width=10)
            back = DashedVMobject(Arrow(b.get_left() + DOWN * 0.35, a.get_right() + DOWN * 0.35, buff=0.15,
                                        color=C_POV, stroke_width=8), num_dashes=16)
            qm = lat("?", 110, color=C_ACC, weight=BOLD).next_to(back, DOWN, buff=0.2)
            title = row_of([("አንድ ቀስት ወይስ ሁለት", INK), lat("?", 66, color=C_ACC, weight=BOLD)], 56, buff=0.15)
            title.move_to(P(0, 2.85))
        fit(title)
        self.sfx("whoosh", -8)
        self.play(GrowFromCenter(a[0]), FadeIn(a[1], scale=0.6), FadeIn(a.lab, shift=UP * 0.2),
                  GrowFromCenter(b[0]), FadeIn(b[1], scale=0.6), FadeIn(b.lab, shift=UP * 0.2),
                  run_time=min(0.8, c.t(0.1)))
        c.until(self.at(c, "ድህነትን") - 0.1)
        self.sfx("pop", -10)
        self.play(GrowArrow(fwd), run_time=0.7)
        self.play(*self.pulse(b, C_CON, 0.5))
        c.until(self.at(c, "በተራው") - 0.2)
        self.sfx("boing", -10)
        self.play(Create(back), run_time=0.8)
        self.play(FadeIn(qm, scale=1.6), FadeIn(title, shift=DOWN * 0.25), run_time=0.45)
        self.play(Wiggle(qm), Wiggle(title[-1]), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(a, b, a.lab, b.lab, fwd, back, qm, title)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("prevents",), "B": ("reduce",), "C": ("one way",), "D": ("inseparable",)}

    def card_in(self):
        self.build_question(Q, highlight=("link",))
        for g in self.q_hl:
            g.set_color(C_ACC)
        for w, col in (("conflict", C_CON), ("poverty", C_POV)):
            for line in self.q_stem:
                g = find_word(line, w)
                if g is not None:
                    g.set_color(col)
                    self.q_hl.add(g)
                    break

    def row_words(self, row, words):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def beat_opts(self, c, letters):
        for k in letters:
            c.until(self.at(c, {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]))
            row = self.opts["ABCD".index(k)]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            g = self.row_words(row, self.KEY[k])
            self.play(g.animate.set_color(C_KEY), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait_rest(c)

    def link_chip_parts(self, a, b, size, extra=()):
        ca = C_CON if a == "ግጭት" else C_POV
        cb = C_CON if b == "ግጭት" else C_POV
        return [am(a, size, color=ca, weight=BOLD), lat("→", size + 4, color=ca, weight=BOLD),
                am(b, size, color=cb, weight=BOLD), *extra]

    def beat_trap(self, c):
        C_ = self.opts[2]
        c.until(self.at(c, "ሲ ነው") - 0.1)
        self.play(C_[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        sz = 22 if PORTRAIT else 24
        c.until(self.at(c, "ግጭት ድህነትን") - 0.1)
        chip = self.row_chip(2, self.link_chip_parts("ግጭት", "ድህነት", sz, [check_mark(r=0.15),
                                                                         am("እውነት", sz, color=C_GOOD, weight=BOLD)]),
                             color=C_ACC)
        self.sfx("pop", -12)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ግን") - 0.2)
        chip2 = self.row_chip(2, self.link_chip_parts("ድህነት", "ግጭት", sz, [lat("?", sz + 8, color=C_ACC,
                                                                                  weight=BOLD)]),
                              color=C_POV)
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        self.play(Wiggle(chip2[1][-1]), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ the two arrows (16:9)
    NY = 1.55          # node row
    CY = -1.2          # card row

    def build_pair(self):
        r = 0.8
        a, b = make_node("conflict", r), make_node("poverty", r)
        a.move_to(P(-5.2, self.NY))
        b.move_to(P(5.2, self.NY))
        a.lab.next_to(a, DOWN, buff=0.12)
        b.lab.next_to(b, DOWN, buff=0.12)
        self.na, self.nb = a, b
        self.lv = {"conflict": ValueTracker(0.0), "poverty": ValueTracker(0.0)}
        self.meters = {}
        for key, n, col in (("conflict", a, C_CON), ("poverty", b, C_POV)):
            fr = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.24, stroke_color=col, stroke_width=2.5
                                  ).move_to(n.get_top() + UP * 0.42)
            tr = self.lv[key]
            bar = always_redraw(lambda fr=fr, tr=tr, col=col: Rectangle(
                width=max(0.01, 1.62 * tr.get_value()), height=0.17, fill_color=col, fill_opacity=0.95,
                stroke_width=0).move_to(fr.get_left() + RIGHT * 0.04, aligned_edge=LEFT))
            up = lat("↑", 26, color=col, weight=BOLD).next_to(fr, LEFT, buff=0.1)
            self.meters[key] = VGroup(fr, up, bar)
        return a, b

    def card_box(self, ic, a, e, w, h=1.8, color=INK):
        box = RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=DIM, stroke_width=2.5,
                               fill_color=C_CARD, fill_opacity=1)
        ic.scale_to_fit_height(h * 0.42)
        if ic.width > w - 0.3:
            ic.scale_to_fit_width(w - 0.3)
        lab = label2(a, e, color, 24, 17, 0.02)
        fit(lab, w - 0.2)
        ic.move_to(box.get_top() + DOWN * (0.18 + ic.height / 2))
        lab.move_to(box.get_bottom() + UP * (0.14 + lab.height / 2))
        g = VGroup(box, ic, lab)
        g.box, g.ic, g.lab = box, ic, lab
        return g

    def hit(self, key, step, extra=(), rt=0.35):
        n = self.na if key == "conflict" else self.nb
        col = C_CON if key == "conflict" else C_POV
        tr = self.lv[key]
        self.frozen(self.meters[key], tr.animate.set_value(min(1.0, tr.get_value() + step)),
                    n[0].animate.set_stroke(width=9), *extra, run_time=rt)
        self.play(n[0].animate.set_stroke(col, width=6), run_time=0.15)

    def beat_arrow1(self, c):
        a, b = self.build_pair()
        head = self.header([("ግጭት", C_CON), lat("→", 44, color=C_CON, weight=BOLD), ("ድህነት", C_POV)])
        arr = Arrow(a.get_right() + UP * 0.3, b.get_left() + UP * 0.3, buff=0.12, color=C_CON, stroke_width=9)
        self.arr1 = arr
        self.sfx("whoosh", -10)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(a), FadeIn(b), FadeIn(a.lab), FadeIn(b.lab),
                  FadeIn(self.meters["poverty"][:2]), run_time=c.t(0.06))
        self.add(self.meters["poverty"][2])
        self.play(GrowArrow(arr), run_time=0.5)
        xs = np.linspace(-5.4, 5.4, 5)
        w = 2.35
        # 1 farm burns
        fm = farm(1.0)
        c1 = self.card_box(fm, "እርሻ", "farms", w).move_to(P(xs[0], self.CY))
        # 2 road cracks
        rd = road(1.0)
        c2 = self.card_box(rd, "መንገድ", "roads", w).move_to(P(xs[1], self.CY))
        # 3 school closes
        sc = school(1.0)
        c3 = self.card_box(sc, "ትምህርት ቤት", "schools", w).move_to(P(xs[2], self.CY))
        # 4 people displaced
        dp = displaced(1.0)
        c4 = self.card_box(dp, "መፈናቀል", "displacement", w).move_to(P(xs[3], self.CY))
        # 5 budget → army
        cn, hm = coin(1.0), helmet(1.0)
        pic = VGroup(cn, lat("→", 30, color=DIM, weight=BOLD), hm).arrange(RIGHT, buff=0.12)
        c5 = self.card_box(pic, "በጀት → ጦር", "budget → army", w).move_to(P(xs[4], self.CY))
        self.cards1 = VGroup(c1, c2, c3, c4, c5)

        def land(card, mk):
            c.until(self.at(c, mk) - 0.1)
            self.sfx("pop", -12)
            self.play(FadeIn(card, shift=UP * 0.25), run_time=0.3)

        land(c1, "እርሻን")
        fl = flame(0.55).move_to(c1.ic.get_center() + UP * 0.05).set_z_index(5)
        self.sfx("thud", -14)
        self.play(FadeIn(fl, scale=0.4), *[s.animate.set_color("#57534E") for s in fm.sprouts],
                  c1.box.animate.set_stroke(C_CON, width=3.5), run_time=0.3)
        self.hit("poverty", 0.2)
        land(c2, "መንገድንና")
        ck = crack(0.7).move_to(c2.ic).set_z_index(5)
        self.sfx("thud", -14)
        self.play(Create(ck), c2.box.animate.set_stroke(C_CON, width=3.5), run_time=0.3)
        self.hit("poverty", 0.2)
        land(c3, "ትምህርት")
        xm = x_mark(r=0.2).move_to(c3.ic.get_corner(UR) + LEFT * 0.1).set_z_index(5)
        self.sfx("wrong", -16)
        self.play(FadeIn(xm, scale=0.5), c3.box.animate.set_stroke(C_CON, width=3.5), run_time=0.3)
        self.hit("poverty", 0.2)
        land(c4, "ሰዎችን")
        self.play(dp.animate.shift(RIGHT * 0.2), c4.box.animate.set_stroke(C_CON, width=3.5), run_time=0.4)
        self.hit("poverty", 0.2)
        land(c5, "በጀቱም")
        self.sfx("whoosh", -14)
        self.play(cn.animate(path_arc=-1.2).move_to(hm.get_center() + UP * 0.12).scale(0.6).set_opacity(0),
                  c5.box.animate.set_stroke(C_CON, width=3.5), run_time=0.55)
        self.hit("poverty", 0.2)
        self.frozen(self.meters["poverty"], *self.pulse(b, C_POV, max(0.3, min(0.8, c.left(0.6)))))
        self.head = head
        self.dmg = VGroup(fl, ck, xm)

    def beat_arrow2(self, c):
        a, b = self.na, self.nb
        head2 = self.header([("ድህነት", C_POV), lat("→", 44, color=C_POV, weight=BOLD), ("ግጭት", C_CON)])
        arr2 = Arrow(b.get_left() + DOWN * 0.3, a.get_right() + DOWN * 0.3, buff=0.12, color=C_POV, stroke_width=9)
        self.arr2 = arr2
        sum1 = am("ያወድማል · ያፈናቅላል", 24, color=C_CON, weight=BOLD).next_to(self.arr1, UP, buff=0.08)
        self.play(FadeOut(self.cards1), FadeOut(self.dmg), self.arr1.animate.set_opacity(0.55),
                  FadeIn(sum1), ReplacementTransform(self.head, head2), run_time=c.t(0.07))
        self.sum1 = sum1
        self.play(FadeIn(self.meters["conflict"][:2]), run_time=0.25)
        self.add(self.meters["conflict"][2])
        c.until(self.at(c, "ግጭትን") - 0.15)
        self.sfx("whoosh", -10)
        self.play(GrowArrow(arr2), run_time=0.55)
        xs = (-3.9, 0.0, 3.9)
        w = 3.2
        jb = jobless(1.0)
        d1 = self.card_box(jb, "ሥራ አጥ ወጣቶች", "jobless youth", w).move_to(P(xs[0], self.CY))
        hd = herders(1.0)
        d2 = self.card_box(hd, "ውስን መሬትና ውሃ", "scarce land & water", w).move_to(P(xs[1], self.CY))
        gv = grievance(1.0)
        d3 = self.card_box(gv, "ቅሬታ", "grievance", w).move_to(P(xs[2], self.CY))
        self.cards2 = VGroup(d1, d2, d3)
        c.until(self.at(c, "ሥራ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(d1, shift=UP * 0.25), run_time=0.3)
        self.play(Wiggle(jb[1:]), run_time=0.4)
        self.hit("conflict", 0.33)
        c.until(self.at(c, "ለውስን") - 0.1)
        self.sfx("pop", -12)
        wv = ValueTracker(100)
        ro = self.readout("", wv, "%", decimals=0, color="#38BDF8", size=26)
        ro_g = VGroup(am("ውሃ", 22, color="#38BDF8", weight=BOLD), ro).arrange(RIGHT, buff=0.1)
        ro_g.next_to(d2.box, UP, buff=0.1)
        self.play(FadeIn(d2, shift=UP * 0.25), FadeIn(ro_g), run_time=0.3)
        pond = hd.pond
        self.play(pond.animate.stretch(0.3, 0).stretch(0.5, 1), wv.animate.set_value(30),
                  hd[1].animate.shift(RIGHT * 0.12), hd[2].animate.shift(LEFT * 0.12), run_time=0.9)
        bang = clash(0.32).move_to(pond.get_center() + UP * 0.42).set_z_index(6)
        self.sfx("thud", -14)
        self.play(FadeIn(bang, scale=0.3), run_time=0.25)
        self.hit("conflict", 0.33)
        c.until(self.at(c, "ቅሬታ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(d3, shift=UP * 0.25), run_time=0.3)
        self.play(Wiggle(gv[-1]), run_time=0.4)
        self.hit("conflict", 0.34)
        self.frozen(self.meters["conflict"], *self.pulse(a, C_CON, max(0.3, min(0.8, c.left(0.6)))))
        self.head = head2
        self.extra2 = VGroup(ro_g, bang)

    # ------------------------------------------------------------------ the vicious cycle (16:9)
    R, CC = 2.25, P(0, 0.45)

    def arcs(self, r_node=0.8, margin=0.28):
        d = (r_node + margin) / self.R
        top = Arc(radius=self.R, start_angle=PI - d, angle=-(PI - 2 * d), arc_center=self.CC, color=C_CON,
                  stroke_width=9)
        top.add_tip(tip_length=0.32, tip_width=0.32)
        bot = Arc(radius=self.R, start_angle=-d, angle=-(PI - 2 * d), arc_center=self.CC, color=C_POV,
                  stroke_width=9)
        bot.add_tip(tip_length=0.32, tip_width=0.32)
        return top, bot

    def beat_cycle(self, c):
        a, b = self.na, self.nb
        head = self.header([lat("vicious cycle", 40, color=C_LOOP, weight=BOLD),
                            ("· የማያቋርጥ አዙሪት", C_LOOP)])
        for key in ("conflict", "poverty"):
            self.meters[key].suspend_updating()
        self.play(FadeOut(self.cards2), FadeOut(self.extra2), FadeOut(self.sum1),
                  FadeOut(self.meters["conflict"]), FadeOut(self.meters["poverty"]), run_time=c.t(0.06))
        self.remove(self.meters["conflict"], self.meters["poverty"])
        top, bot = self.arcs()
        pa, pb = self.CC + LEFT * self.R, self.CC + RIGHT * self.R
        self.arr1.set_opacity(1)
        c.until(self.at(c, "ሲገናኙ") - 0.3)
        self.sfx("whoosh", -10)
        self.play(a.animate.move_to(pa), b.animate.move_to(pb),
                  a.lab.animate.next_to(pa + LEFT * 0.95, LEFT, buff=0.2),
                  b.lab.animate.next_to(pb + RIGHT * 0.95, RIGHT, buff=0.2),
                  ReplacementTransform(self.arr1, top), ReplacementTransform(self.arr2, bot), run_time=1.1)
        self.top_arc, self.bot_arc = top, bot
        c.until(self.at(c, "ክብ") - 0.1)
        theta = ValueTracker(PI)
        spark = always_redraw(lambda: Dot(self.CC + self.R * np.array([np.cos(theta.get_value()),
                                                                       np.sin(theta.get_value()), 0]),
                                          radius=0.13, color=WHITE).set_z_index(9))
        rounds = ValueTracker(0)
        ro = self.readout("", rounds, "", decimals=0, color=C_LOOP, size=56)
        ro_g = VGroup(am("ዙር", 30, color=C_LOOP, weight=BOLD), ro).arrange(RIGHT, buff=0.2).move_to(self.CC)
        self.add(spark)
        self.play(FadeIn(ro_g), ReplacementTransform(self.head, head), run_time=0.35)
        n_rounds = 3
        each = max(0.7, (c.dur - c.elapsed - 0.5) / n_rounds)
        for k in range(n_rounds):
            self.sfx("tick", -14)
            self.frozen(ro_g, theta.animate.set_value(PI - TAU * (k + 1)), a.animate.scale(1.05),
                        b.animate.scale(1.05), run_time=each * 0.9, rate_func=rate_functions.linear)
            self.play(rounds.animate.set_value(k + 1), run_time=min(0.12, each * 0.1))
        self.spark, self.theta, self.ro_g = spark, theta, ro_g
        self.head = head
        self.wait_rest(c, 0.5)

    def beat_inseparable(self, c):
        a, b = self.na, self.nb
        head = self.header([lat("Inseparable", 40, color=C_LOOP, weight=BOLD), ("· የማይነጣጠሉ", C_LOOP)])
        self.remove(self.spark)
        feed = VGroup(am("አንዱ ሌላውን", 28, color=INK, weight=BOLD), am("ይመግባል", 28, color=INK, weight=BOLD),
                      lat("each feeds the other", 17, color=DIM)).arrange(DOWN, buff=0.08).move_to(self.CC)
        fit(feed, 2.0)
        self.play(ReplacementTransform(self.head, head), FadeOut(self.ro_g), run_time=c.t(0.06))
        c.until(self.at(c, "አንዱ") - 0.1)
        self.play(FadeIn(feed, shift=UP * 0.15), run_time=0.35)
        self.sfx("pop", -12)
        self.play(Indicate(self.top_arc, color=WHITE, scale_factor=1.0), *self.pulse(b, C_CON, 0.6))
        self.sfx("pop", -12)
        self.play(Indicate(self.bot_arc, color=WHITE, scale_factor=1.0), *self.pulse(a, C_POV, 0.6))
        c.until(self.at(c, "አብረው") - 0.2)
        loop = VGroup(a, b, a.lab, b.lab, self.top_arc, self.bot_arc, feed)
        band = RoundedRectangle(corner_radius=0.6, width=loop.width + 0.5, height=2.4,
                                stroke_color=C_LOOP, stroke_width=6).move_to(self.CC)
        knot = VGroup(*[Ellipse(width=0.5, height=0.28, stroke_color=C_LOOP, stroke_width=6).rotate(s * 0.5)
                        .move_to(band.get_top() + RIGHT * s * 0.22) for s in (-1, 1)],
                      Dot(band.get_top(), radius=0.09, color=C_LOOP))
        trav = self.header([("አብረው ይጓዛሉ", C_LOOP), lat("· travel together", 34, color=C_LOOP, weight=BOLD)])
        self.sfx("sparkle", -12)
        self.play(Create(band), FadeIn(knot, scale=0.5), ReplacementTransform(head, trav), run_time=0.6)
        allg = VGroup(loop, band, knot)
        self.play(allg.animate.shift(RIGHT * 0.7), rate_func=there_and_back, run_time=max(0.5, c.left(0.75)))
        self.wait_rest(c, 0.5)

    # ------------------------------------------------------------------ after the reveal
    def beat_why(self, c):
        tg = getattr(self, "answer_tag", None)
        if tg is not None:
            box = self.opts[self.answer_k][0]
            if not (tg.get_top()[1] <= box.get_top()[1] + 0.01):
                self.play(FadeOut(tg), run_time=0.2)
        sz = 22 if PORTRAIT else 24
        items = [
            ("A", "ድህነት ግጭትን", self.link_chip_parts("ድህነት", "ግጭት", sz, [lat("↑", sz + 6, color=C_CON, weight=BOLD),
                                                                          am("ያባብሳል", sz, color=INK, weight=BOLD)])),
            ("B", "ግጭት ድህነትን", self.link_chip_parts("ግጭት", "ድህነት", sz, [lat("↑", sz + 6, color=C_POV, weight=BOLD),
                                                                          am("ይጨምራል", sz, color=INK, weight=BOLD)])),
        ]
        for k, mk, parts in items:
            c.until(self.at(c, mk) - 0.05)
            i = "ABCD".index(k)
            chip = self.row_chip(i, parts, C_BAD, cover=0.6)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ትስስሩም") - 0.05)
        ow = one_way(0.8)
        cross = Line(ow.get_corner(DL) + DOWN * 0.05, ow.get_corner(UR) + UP * 0.05, color=C_BAD, stroke_width=5)
        chip = self.row_chip(2, [VGroup(ow, cross), lat("→", sz, color=DIM), two_way(0.8),
                                 am("ሁለት አቅጣጫ", sz, color=C_LOOP, weight=BOLD)], C_BAD, cover=0.6)
        self.sfx("pop", -14)
        self.play(self.opts[2].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        self.play(Wiggle(chip[1][2]), run_time=0.45)
        self.wait_rest(c)

    def xy_diagram(self, size):
        bx = lambda s: VGroup(RoundedRectangle(corner_radius=0.14, width=1.5, height=1.1, stroke_color=INK,  # noqa
                                               stroke_width=3, fill_color=C_PANEL, fill_opacity=1),
                              lat(s, size + 6, weight=BOLD))
        x, y = bx("X"), bx("Y")
        VGroup(x, y).arrange(RIGHT, buff=3.2)
        for g in (x, y):
            g[1].move_to(g[0])
        f = Arrow(x.get_right() + UP * 0.22, y.get_left() + UP * 0.22, buff=0.1, color=C_CON, stroke_width=8)
        bk = Arrow(y.get_left() + DOWN * 0.22, x.get_right() + DOWN * 0.22, buff=0.1, color=C_POV, stroke_width=8)
        qf = lat("?", size, color=C_ACC, weight=BOLD).next_to(f, UP, buff=0.05)
        qb = lat("?", size, color=C_ACC, weight=BOLD).next_to(bk, DOWN, buff=0.05)
        return VGroup(x, y, f, bk, qf, qb)

    def beat_tip(self, c):
        line = row_of([("ትስስር", C_ACC), lat("(link)", 26, color=C_ACC), ("ሲጠየቅ", INK)], 34)
        dg = self.xy_diagram(30)
        g = self.card("የፈተና ምክር", [line, dg])
        box, content = g
        for m in dg[2:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ትስስር") - 0.1)
        self.play(FadeIn(line, shift=UP * 0.15), FadeIn(dg[:2]), run_time=0.45)
        c.until(self.at(c, "ሁለቱንም") - 0.1)
        self.sfx("pop", -12)
        self.play(dg[2].animate.set_opacity(1), dg[4].animate.set_opacity(1), run_time=0.45)
        c.until(self.at(c, "ቀስቱ") - 0.1)
        self.sfx("whoosh", -12)
        self.play(dg[3].animate.set_opacity(1), dg[5].animate.set_opacity(1), run_time=0.45)
        self.play(Wiggle(dg[5]), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_tip(self, c):
        dg = self.xy_diagram(28)
        line = row_of([("ሁለቱንም አቅጣጫ", C_ACC), ("ፈትሹ", INK)], 34)
        g = self.card("አስታውሱ", [line, dg])
        box, content = g
        for m in (*dg[2:], line):
            m.set_opacity(0)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), FadeIn(dg[:2]), run_time=c.t(0.15))
        c.until(self.at(c, "ሁለቱንም") - 0.15)
        self.sfx("pop", -12)
        self.play(*[m.animate.set_opacity(1) for m in (*dg[2:], line)], run_time=0.45)
        self.play(Wiggle(dg[4:]), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok: the loop in portrait
    def beat_tt_cycle(self, c):
        R, cc, r = 2.0, P(L["cx"], 1.0), 0.68
        a, b = make_node("conflict", r), make_node("poverty", r)
        pa, pb = cc + UP * R, cc + DOWN * R
        a.move_to(pa)
        b.move_to(pb)
        a.lab.next_to(a, LEFT, buff=0.75)
        b.lab.next_to(b, LEFT, buff=0.75)
        d = (r + 0.25) / R
        right = Arc(radius=R, start_angle=PI / 2 - d, angle=-(PI - 2 * d), arc_center=cc, color=C_CON, stroke_width=9)
        right.add_tip(tip_length=0.3, tip_width=0.3)
        left = Arc(radius=R, start_angle=-PI / 2 - d, angle=-(PI - 2 * d), arc_center=cc, color=C_POV, stroke_width=9)
        left.add_tip(tip_length=0.3, tip_width=0.3)
        head = self.header([("ግጭት", C_CON), lat("·", 40, color=DIM), ("ድህነት", C_POV)], size=44)
        head2 = self.header([lat("vicious cycle", 40, color=C_LOOP, weight=BOLD)], size=44)
        sub2 = am("የማያቋርጥ አዙሪት", 30, color=C_LOOP, weight=BOLD).next_to(head2, DOWN, buff=0.1)
        ics_r = [farm(0.5), school(0.5), displaced(0.5)]
        for ic, ang in zip(ics_r, (PI / 4, 0, -PI / 4)):
            ic.scale_to_fit_height(0.6).move_to(cc + (R + 0.75) * np.array([np.cos(ang), np.sin(ang), 0]))
        dmg = [flame(0.35).move_to(ics_r[0]), x_mark(r=0.14).move_to(ics_r[1].get_corner(UR)), VGroup()]
        ics_l = [jobless(0.5), herders(0.5)]
        for ic, ang in zip(ics_l, (PI + PI / 8, PI - PI / 8)):
            ic.scale_to_fit_height(0.6)
            ic.move_to(cc + (R + 0.65) * np.array([np.cos(ang), np.sin(ang), 0]))
            if ic.get_left()[0] < L["cx"] - L["max_w"] / 2 - 0.1:
                ic.shift(RIGHT * (L["cx"] - L["max_w"] / 2 - 0.1 - ic.get_left()[0]))
        self.sfx("whoosh", -10)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(a), FadeIn(b), FadeIn(a.lab), FadeIn(b.lab),
                  run_time=c.t(0.07))
        self.play(Create(right), run_time=0.6)
        for ic, dm in zip(ics_r, dmg):
            self.sfx("pop", -14)
            self.play(FadeIn(ic, scale=0.5), FadeIn(dm, scale=0.5), run_time=0.25)
        self.play(*self.pulse(b, C_CON, 0.35))
        c.until(self.at(c, "ድህነትም") - 0.15)
        self.sfx("whoosh", -10)
        self.play(Create(left), run_time=0.6)
        for ic in ics_l:
            self.sfx("pop", -14)
            self.play(FadeIn(ic, scale=0.5), run_time=0.25)
        self.play(*self.pulse(a, C_POV, 0.35))
        c.until(self.at(c, "የማያቋርጥ") - 0.15)
        theta = ValueTracker(PI / 2)
        spark = always_redraw(lambda: Dot(cc + R * np.array([np.cos(theta.get_value()), np.sin(theta.get_value()), 0]),
                                          radius=0.12, color=WHITE).set_z_index(9))
        rounds = ValueTracker(0)
        ro = self.readout("", rounds, "", decimals=0, color=C_LOOP, size=52)
        ro_g = VGroup(am("ዙር", 28, color=C_LOOP, weight=BOLD), ro).arrange(RIGHT, buff=0.15).move_to(cc)
        self.add(spark)
        self.sfx("sparkle", -12)
        self.play(ReplacementTransform(head, head2), FadeIn(sub2, shift=DOWN * 0.1), FadeIn(ro_g), run_time=0.35)
        n_rounds = 2
        each = max(0.6, (c.dur - c.elapsed - 0.3) / n_rounds)
        for k in range(n_rounds):
            self.sfx("tick", -14)
            self.frozen(ro_g, theta.animate.set_value(PI / 2 - TAU * (k + 1)), a.animate.scale(1.06),
                        b.animate.scale(1.06), run_time=each * 0.88, rate_func=rate_functions.linear)
            self.play(rounds.animate.set_value(k + 1), run_time=min(0.12, each * 0.1))
        self.remove(spark)


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": False, "C": False, "D": True}
RECAP = ["ግጭት → ድህነት · እርሻ፣ መንገድ፣ ትምህርት ቤት", "ድህነት → ግጭት · ሥራ አጥነት፣ መሬት፣ ውሃ",
         "vicious cycle → መልሱ D"]


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c, frac=0.6)
        self.card_in()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.remove(self.brand)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("arrow1") as c:
            self.clear(c.t(0.05))
            self.beat_arrow1(c)
        with self.cue("arrow2") as c:
            self.beat_arrow2(c)
        with self.cue("cycle") as c:
            self.beat_cycle(c)
        with self.cue("inseparable") as c:
            self.beat_inseparable(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ግጭት ድህነትን", "ድህነትም", "ይህ አዙሪት"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "Globalization በታዳጊ አገሮች")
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
        self.card_in()
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_cycle") as c:
            self.clear(c.t(0.04))
            self.beat_tt_cycle(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.08))
            self.beat_tt_tip(c)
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
