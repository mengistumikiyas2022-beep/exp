"""2017 E.C. History · Question 6 — which is true about Christianity in Aksum? It spread rapidly after it became a
state religion (A).

No key is published for this paper; answer determined independently (see question.md, "Answer check").
What the animation shows:
    * hook: a gold coin with the old crescent-and-disc flips to a "?"; two identical neutral cards,
      "Egyptian monks?" and "the king's palace?" — how did Christianity come to Aksum?
    * the trap: Aksum's bishops came from Egypt for centuries → C. But who brought it FIRST?
    * MAP (Levant → Red Sea → Horn): Frumentius, a young Syrian Christian from Tyre, travels down the Red Sea by ship
      to Adulis, then to the court at Aksum, where he teaches the young prince Ezana
    * COIN: King Ezana accepts Christianity (4th century) — the coin's crescent-and-disc morphs into a cross, and a
      STATE RELIGION stamp lands
    * Frumentius goes to Alexandria; Athanasius consecrates him bishop → Abba Salama (Egypt's role: consecration only)
    * SPREAD: four tiers (court → nobles → towns → countryside) light up top-down with a live "spread" meter;
      the Nine Saints (late 5th century) arrive, a Ge'ez book, monasteries on ambas light the countryside
    * CURVE: spread over time — flat before (a few foreign merchants), rising after the state-religion line, faster still
    * B: crown above a church; red "persecution?" arrows break on a royal shield → protected
    * C: introduced by Frumentius (Syrian, via the court) vs Egypt: a mitre — consecration only
    * D: a "royal power" gauge rises (church allied with the throne; the cross on the coins) → stronger, not weaker
Colours: throne/state gold, Christianity sky blue, Frumentius orange, Egypt violet, Nine Saints teal; persecution red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (ALEX_LEG, C_EGY, C_FAITH, C_FRU, C_KING, C_SAINT, INLAND, LAND_LEG, PLACES, SEA_LEG,  # noqa: E402
                        HornMap, book, church, coin, cross_sign, crown, hut, mitre, monastery, person, shield,
                        ship, stele)

Q = json.loads((HERE / "script.json").read_text())["question"]

if PORTRAIT:
    H = dict(title_y=4.85, coin=np.array([-0.3, 3.15, 0]), coin_r=0.95, cards=(np.array([-0.3, 0.95, 0]),
             np.array([-0.3, -0.75, 0])), card_w=6.2)
    M = dict(w=4.0, c=np.array([-0.3, 2.62, 0]))
    T = dict(x=-0.3, widths=(2.8, 3.8, 4.8, 5.6), ys=(3.25, 2.05, 0.85, -0.35), h=1.0, lab=26, en=False,
             meter=np.array([-0.3, 4.45, 0]), meter_len=5.0, vertical=False)
else:
    H = dict(title_y=3.3, coin=np.array([0.0, 1.05, 0]), coin_r=1.05, cards=(np.array([-3.35, -1.75, 0]),
             np.array([3.35, -1.75, 0])), card_w=6.0)
    M = dict(w=4.6, c=np.array([-4.35, -0.05, 0]))
    T = dict(x=-1.4, widths=(3.6, 4.8, 6.0, 7.2), ys=(2.2, 1.1, 0.0, -1.1), h=0.95, lab=28, en=True,
             meter=np.array([5.6, 0.3, 0]), meter_len=4.2, vertical=True)

TIERS = (("ቤተ መንግሥት", "court"), ("መኳንንት", "nobles"), ("ከተሞች", "towns"), ("ገጠር", "countryside"))


def label2(a, e, color, sa=30, se=22, buff=0.06):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


def plate(m, color="#0B0E13", op=0.85):
    return VGroup(BackgroundRectangle(m, color=color, fill_opacity=op, buff=0.06), m)


class Q06(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q6"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def meter(self, tracker, color, length, vertical=True, head=("ስርጭት", "spread")):
        if vertical:
            frame = RoundedRectangle(corner_radius=0.1, width=0.6, height=length, stroke_color=INK, stroke_width=3)
        else:
            frame = RoundedRectangle(corner_radius=0.1, width=length, height=0.42, stroke_color=INK, stroke_width=3)

        def fill():
            v = min(1.0, max(0.0, tracker.get_value()))
            if vertical:
                r = Rectangle(width=0.46, height=max(0.01, (length - 0.14) * v), fill_color=color, fill_opacity=1,
                              stroke_width=0)
                r.move_to(frame.get_bottom() + UP * (0.07 + r.height / 2))
            else:
                r = Rectangle(width=max(0.01, (length - 0.14) * v), height=0.28, fill_color=color, fill_opacity=1,
                              stroke_width=0)
                r.move_to(frame.get_left() + RIGHT * (0.07 + r.width / 2))
            return r
        bar = always_redraw(fill)
        if vertical:
            lbl = label2(head[0], head[1], color, 26, 20).next_to(frame, UP, buff=0.15)
        else:
            lbl = am(head[0] + " · " + head[1], 24, color=color, weight=BOLD).next_to(frame, UP, buff=0.12)
        g = VGroup(frame, bar, lbl)
        g.frame = frame
        return g

    def build_map(self):
        m = HornMap(M["w"]).move_to(M["c"])
        self.m = m
        return m

    def place(self, key, name, color, size=20, side=RIGHT, r=0.06):
        m = self.m
        d = Dot(m.ll(*PLACES[key]), radius=r, color=color).set_z_index(6)
        t = plate(lat(name, size, color=color, weight=BOLD)).next_to(d, side, buff=0.08).set_z_index(6)
        return VGroup(d, t)

    def flip_coin(self, cn, motif, rt):
        """spin the coin edge-on, swap its symbol, spin back."""
        new = coin(cn.r, motif).move_to(cn).set_z_index(cn.z_index)
        new.r = cn.r
        self.play(cn.animate.stretch(0.04, 0), run_time=rt / 2, rate_func=rush_into)
        new.stretch(0.04, 0)
        self.remove(cn)
        self.add(new)
        self.play(new.animate.stretch(25, 0), run_time=rt / 2, rate_func=rush_from)
        return new

    def make_coin(self, r, motif):
        cn = coin(r, motif)
        cn.r = r
        return cn

    # ------------------------------------------------------------------ hook
    def hook_card(self, icon, text, pos):
        W = H["card_w"]
        box = RoundedRectangle(corner_radius=0.18, width=W, height=1.45, stroke_color=INK, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        icon.scale_to_fit_height(1.0)
        icon.move_to(box.get_left() + RIGHT * (0.3 + icon.width / 2))
        q = lat("?", 60, color=C_ACC, weight=BOLD).move_to(box.get_right() + LEFT * 0.45)
        t = am(text, 32 if PORTRAIT else 34, weight=BOLD)
        avail = q.get_left()[0] - icon.get_right()[0] - 0.4
        if t.width > avail:
            t.scale_to_fit_width(avail)
        t.move_to([(icon.get_right()[0] + q.get_left()[0]) / 2, box.get_y(), 0])
        g = VGroup(box, icon, t, q).move_to(pos)
        g.q = q
        return g

    def beat_hook(self, c):
        title = am("ክርስትና ወደ አክሱም እንዴት ገባ?", L["title"] - 16, weight=BOLD).move_to([L["cx"], H["title_y"], 0])
        fit(title)
        cn = self.make_coin(H["coin_r"], "crescent").move_to(H["coin"])
        monk = VGroup(person(1.0, robe="#78716C", hood=True), ship(0.32)).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
        king = VGroup(crown(0.7), stele(0.42)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
        left = self.hook_card(monk, "የግብፅ መነኮሳት", H["cards"][0])
        right = self.hook_card(king, "የንጉሡ ቤተ መንግሥት", H["cards"][1])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), DrawBorderThenFill(cn), run_time=min(0.9, c.t(0.12)))
        cn = self.flip_coin(cn, "?", min(0.6, c.t(0.08)))
        c.until(self.at(c, "በግብፅ"))
        self.sfx("pop", -10)
        self.play(FadeIn(left, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(right, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        self.play(Wiggle(left.q), Wiggle(right.q), Wiggle(cn, scale_value=1.05), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, cn, left, right)

    # ------------------------------------------------------------------ question card
    def show_opts(self, c, pairs):
        for i, mk in pairs:
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.35)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        C = self.opts[2]
        self.play(C[0].animate.set_stroke(C_EGY, width=5), run_time=c.t(0.08))
        chip1 = self.row_chip(2, [mitre(0.4), am("ጳጳሳቱ ከግብፅ ይመጡ ነበር", 24, color=C_EGY, weight=BOLD)],
                              color=C_EGY, cover=0.6)
        self.sfx("pop", -10)
        self.play(C.animate.set_opacity(0.6), FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(2, [am("መጀመሪያ ያመጣው ማን ነው?", 24, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.6)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.1))
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ map story (YouTube)
    def beat_voyage(self, c):
        m = self.build_map()
        head = label2("4ኛው ክፍለ ዘመን", "4th century", C_KING, 34, 24).move_to([2.6, 2.75, 0])
        self.play(FadeIn(m.sea), DrawBorderThenFill(m.land), FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.12))
        aks = self.place("aksum", "Aksum", C_KING, 20, LEFT, r=0.08)
        adu = self.place("adulis", "Adulis", INK, 16, RIGHT)
        self.play(FadeIn(aks), FadeIn(adu), run_time=c.t(0.05))
        c.until(self.at(c, "ፍሬምናጦስ"))
        fr = person(1.4, C_FRU)
        fr.add(cross_sign(0.11, WHITE).move_to(fr[0].get_center() + DOWN * 0.08))
        fr.move_to([0.0, 0.5, 0])
        name = VGroup(am("ፍሬምናጦስ", 36, color=C_FRU, weight=BOLD), lat("Frumentius", 26, color=C_FRU),
                      am("ሶርያዊ ክርስቲያን · Syrian Christian", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        name.next_to(fr, RIGHT, buff=0.4)
        tyre = self.place("tyre", "Tyre", C_FRU, 18, LEFT)
        self.sfx("pop", -10)
        self.play(FadeIn(fr, shift=UP * 0.2), FadeIn(name, shift=LEFT * 0.2), FadeIn(tyre, scale=0.5),
                  Flash(tyre[0], color=C_FRU, line_length=0.15, flash_radius=0.25), run_time=c.t(0.14))
        land = DashedVMobject(m.line(LAND_LEG, C_FRU, 3), num_dashes=10)
        self.play(Create(land), run_time=c.t(0.08))
        c.until(self.at(c, "በቀይ ባሕር"))
        sea = m.line(SEA_LEG, C_FRU, 3)
        sh = ship(0.2).move_to(sea.get_start()).set_z_index(7)
        trail = DashedVMobject(sea.copy(), num_dashes=24)
        sea_l = plate(am("ቀይ ባሕር · Red Sea", 18, color="#93C5FD", weight=BOLD)).rotate(-1.0).move_to(m.ll(37.6, 22.6))
        self.sfx("whoosh", -12)
        self.play(FadeIn(sh, scale=0.5), FadeIn(sea_l), run_time=0.3)
        self.play(MoveAlongPath(sh, sea, rate_func=smooth), Create(trail, rate_func=smooth), run_time=max(0.5, c.left(0.75)))
        self.mapbits = VGroup(aks, adu, tyre, land, trail, sea_l)
        self.voy = dict(head=head, fr=fr, name=name, ship=sh)

    def beat_court(self, c):
        m, v = self.m, self.voy
        inland = m.line(INLAND, C_FRU, 4)
        glow = Circle(radius=0.32, fill_color=C_KING, fill_opacity=0.3, stroke_color=C_KING, stroke_width=3).move_to(
            m.ll(*PLACES["aksum"])).set_z_index(5)
        st = stele(1.05).move_to([-0.1, 0.55, 0])
        self.play(FadeOut(v["ship"]), Create(inland), FadeOut(v["name"]), v["fr"].animate.scale(0.8).move_to([2.3, -0.75, 0]),
                  run_time=c.t(0.14))
        self.sfx("ding", -12)
        self.play(FadeIn(glow, scale=0.5), FadeIn(st, shift=UP * 0.3), run_time=c.t(0.1))
        hall = label2("የአክሱም ቤተ መንግሥት", "the royal court", C_KING, 26, 20).next_to(st, DOWN, buff=0.2)
        self.play(FadeIn(hall), run_time=c.t(0.06))
        fr_l = lat("Frumentius", 22, color=C_FRU, weight=BOLD).next_to(v["fr"], DOWN, buff=0.12)
        self.play(FadeIn(fr_l), run_time=0.2)
        c.until(self.at(c, "ልዑል"))
        pr = person(0.9, robe=C_KING)
        cr = crown(0.32).next_to(pr, UP, buff=0.02)
        prince = VGroup(pr, cr).move_to([4.8, -0.9, 0])
        pr_l = label2("ልዑል ኢዛና", "prince Ezana", C_KING, 26, 20).next_to(prince, DOWN, buff=0.12)
        self.sfx("pop", -10)
        self.play(FadeIn(prince, shift=UP * 0.2), FadeIn(pr_l), run_time=c.t(0.1))
        c.until(self.at(c, "አስተማረ"))
        bk = book(0.45, C_FAITH, None).move_to(v["fr"].get_top() + UP * 0.35)
        arc = ArcBetweenPoints(bk.get_center(), prince.get_top() + UP * 0.35 + LEFT * 0.1, angle=-PI / 3)
        self.play(FadeIn(bk, scale=0.5), run_time=0.3)
        self.play(MoveAlongPath(bk, arc), run_time=min(1.0, c.left(0.5)))
        self.play(Flash(bk, color=C_FAITH, line_length=0.18, flash_radius=0.4), run_time=max(1 / 30, c.left(0.7)))
        self.court = VGroup(st, hall, fr_l, bk, pr_l)
        self.voy.update(prince=prince, glow=glow, inland=inland)

    def beat_ezana(self, c):
        v = self.voy
        self.drop(self.court, v["fr"], rt=c.t(0.06))
        prince = v["prince"]
        king_l = label2("ንጉሥ ኢዛና", "King Ezana", C_KING, 30, 22)
        self.play(prince.animate.scale(1.35).move_to([0.3, 0.5, 0]), run_time=c.t(0.1))
        king_l.next_to(prince, DOWN, buff=0.15)
        cn = self.make_coin(1.15, "crescent").move_to([3.5, 0.7, 0])
        cap = label2("የኢዛና ሳንቲም", "Ezana's coin", GOLD_C, 24, 20).next_to(cn, DOWN, buff=0.2)
        self.play(FadeIn(king_l), DrawBorderThenFill(cn), FadeIn(cap), run_time=c.t(0.12))
        c.until(self.at(c, "ተቀበለ"))
        self.sfx("whoosh", -12)
        cn = self.flip_coin(cn, "cross", 0.7)
        self.sfx("ding", -10)
        swap = VGroup(am("ጨረቃ", 22, color=DIM), Arrow(LEFT, RIGHT, color=C_FAITH, stroke_width=5).scale(0.35),
                      am("መስቀል", 22, color=C_FAITH, weight=BOLD)).arrange(RIGHT, buff=0.12).next_to(cap, DOWN, buff=0.15)
        self.play(Flash(cn, color=C_FAITH, line_length=0.3, flash_radius=1.35, num_lines=16), FadeIn(swap),
                  v["glow"].animate.set_fill(C_FAITH, 0.45).set_stroke(C_FAITH), run_time=0.6)
        c.until(self.at(c, "የመንግሥት"))
        stamp = self.badge("የመንግሥት ሃይማኖት · STATE RELIGION", color=C_KING, size=26).rotate(0.06)
        stamp.move_to([2.2, -2.2, 0]).set_z_index(12)
        self.sfx("pop", -4)
        self.play(FadeIn(stamp, scale=2.0), run_time=0.25, rate_func=rush_into)
        self.play(Wiggle(stamp, scale_value=1.05), run_time=max(1 / 30, c.left(0.7)))
        self.ez = VGroup(prince, king_l, cn, cap, swap, stamp)

    def beat_salama(self, c):
        m, v = self.m, self.voy
        self.drop(self.ez, rt=c.t(0.05))
        alex = self.place("alex", "Alexandria", C_EGY, 18, DOWN, r=0.08)
        path = m.line(ALEX_LEG, C_EGY, 3)
        trail = DashedVMobject(path.copy(), num_dashes=18)
        dot = Dot(path.get_start(), radius=0.09, color=C_FRU).set_z_index(8)
        fr = person(1.3, C_FRU).move_to([1.2, 0.3, 0])
        fr_l = lat("Frumentius", 24, color=C_FRU, weight=BOLD).next_to(fr, DOWN, buff=0.12)
        self.play(FadeIn(alex, scale=0.5), FadeIn(dot), FadeIn(fr, shift=UP * 0.2), FadeIn(fr_l), run_time=c.t(0.08))
        self.play(MoveAlongPath(dot, path), Create(trail), run_time=c.t(0.18))
        c.until(self.at(c, "አትናቴዎስ"))
        ath = label2("አትናቴዎስ", "Athanasius of Alexandria", C_EGY, 28, 20).move_to([4.4, 1.55, 0])
        mt = mitre(0.9).next_to(ath, DOWN, buff=0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(ath, shift=DOWN * 0.2), FadeIn(mt, scale=0.5), run_time=c.t(0.1))
        self.play(mt.animate.scale(0.45).next_to(fr, UP, buff=0.02), run_time=c.t(0.12))
        c.until(self.at(c, "አባ ሰላማ"))
        title = label2("አባ ሰላማ", "Abba Salama · first bishop of Aksum", C_FAITH, 32, 20).next_to(fr_l, DOWN, buff=0.2)
        title.set_x(2.2)
        note = plate(am("ግብፅ → ሹመት ብቻ (consecration)", 24, color=C_EGY, weight=BOLD)).move_to([4.4, -2.2, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(title, shift=UP * 0.2), MoveAlongPath(dot, path.copy().reverse_direction()), run_time=min(1.2, c.left(0.5)))
        self.play(FadeIn(note, shift=LEFT * 0.2), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the spread (tiers + meter)
    def build_tiers(self):
        tiers = VGroup()
        for i, ((a, e), w, y) in enumerate(zip(TIERS, T["widths"], T["ys"])):
            box = RoundedRectangle(corner_radius=0.14, width=w, height=T["h"], stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1).move_to([T["x"], y, 0])
            txt = am(a + (" · " + e if T["en"] else ""), T["lab"], color=INK, weight=BOLD).set_z_index(5)
            mark = cross_sign(0.16, C_FAITH).set_opacity(0).set_z_index(5)
            if i == 3:   # countryside: label on the left, villages across the rest
                txt.move_to(box.get_left() + RIGHT * (0.25 + txt.width / 2))
                x0, x1 = txt.get_right()[0] + 0.45, box.get_right()[0] - 0.35
                n = 7 if not PORTRAIT else 5
                huts = VGroup(*[hut(1.1).move_to([x, y, 0]) for x in np.linspace(x0, x1, n)]).set_z_index(4)
            else:
                txt.move_to(box)
                huts = VGroup()
            mark.move_to(box.get_right() + RIGHT * 0.3)
            t = VGroup(box, txt, mark, huts)
            t.box, t.txt, t.mark, t.huts = box, txt, mark, huts
            tiers.add(t)
        return tiers

    def light(self, t, frac=1.0):
        anims = [t.box.animate.set_fill(C_FAITH, 0.2).set_stroke(C_FAITH, 4), t.mark.animate.set_opacity(1)]
        k = int(round(len(t.huts) * frac))
        for h in t.huts[:k]:
            anims.append(h[0].animate.set_fill(C_FAITH, 0.9))
        return anims

    def beat_spread(self, c, keys=("ከቤተ", "መኳንንት", "ከተሞች", "ገጠር"), levels=(0.12, 0.28, 0.45, 0.6),
                    last_frac=0.43):
        tiers = self.build_tiers()
        sp = ValueTracker(0.0)
        mt = self.meter(sp, C_FAITH, T["meter_len"], vertical=T["vertical"])
        mt.shift(T["meter"] - mt.frame.get_center())
        arrow = None
        if not PORTRAIT:
            arrow = Arrow([-6.4, T["ys"][0] + 0.4, 0], [-6.4, T["ys"][3] - 0.4, 0], color=C_FAITH, stroke_width=8,
                          buff=0, max_tip_length_to_length_ratio=0.08)
            arrow_l = am("ከላይ ወደ ታች", 22, color=C_FAITH, weight=BOLD).rotate(PI / 2).next_to(arrow, RIGHT, buff=0.08)
        self.play(LaggedStart(*[FadeIn(VGroup(t.box, t.txt, t.huts), shift=DOWN * 0.15) for t in tiers], lag_ratio=0.15),
                  FadeIn(mt), run_time=c.t(0.16))
        for i, (mk, lv) in enumerate(zip(keys, levels)):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            anims = self.light(tiers[i], last_frac if i == 3 else 1.0) + [sp.animate.set_value(lv)]
            if arrow is not None and i == 0:
                anims += [GrowArrow(arrow), FadeIn(arrow_l)]
            self.play(*anims, run_time=min(0.6, c.t(0.1)))
        self.wait(max(0, c.left(0.2)))
        self.tiers, self.sp, self.mt = tiers, sp, mt

    def beat_saints(self, c):
        tiers, sp = self.tiers, self.sp
        country = tiers[3]
        head = label2("ዘጠኙ ቅዱሳን", "Nine Saints · late 5th c.", C_SAINT, 30, 20).move_to([2.9, 2.45, 0])
        saints = VGroup(*[person(0.32, C_SAINT) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.12)
        saints.next_to(head, DOWN, buff=0.2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(s, shift=LEFT * 0.4) for s in saints],
                  lag_ratio=0.08), run_time=c.t(0.18))
        c.until(self.at(c, "ግዕዝ"))
        bk = book(0.75, C_SAINT, "ግዕዝ").next_to(saints, RIGHT, buff=0.3)
        bl = lat("Ge'ez", 20, color=C_SAINT).next_to(bk, DOWN, buff=0.08)
        self.sfx("pop", -10)
        self.play(FadeIn(bk, scale=0.5), FadeIn(bl), sp.animate.set_value(0.72), run_time=c.t(0.1))
        c.until(self.at(c, "ገዳማት"))
        mons = VGroup()
        for h in country.huts[1::2]:
            mons.add(monastery(0.42).move_to(h.get_center() + UP * 0.02))
        self.play(*[s.animate.move_to(country.box.get_center() + RIGHT * (i - 4) * 0.35 + DOWN * 0.15).set_opacity(0)
                    for i, s in enumerate(saints)], run_time=0.5)
        self.sfx("ding", -10)
        self.play(*[FadeOut(h) for h in country.huts[1::2]], LaggedStart(*[FadeIn(mo, scale=0.4) for mo in mons], lag_ratio=0.2),
                  *[h[0].animate.set_fill(C_FAITH, 0.9) for h in country.huts[0::2]],
                  country.box.animate.set_stroke(C_SAINT, 5), sp.animate.set_value(0.92), run_time=min(1.2, c.left(0.6)))
        self.wait(max(0, c.left(0.9)))
        self.remove(saints)

    # ------------------------------------------------------------------ spread over time (curve)
    @staticmethod
    def f(x):
        if x <= 3:
            return 0.05 + 0.03 * x / 3
        if x <= 6.5:
            return 0.08 + 0.42 * ((x - 3) / 3.5) ** 1.15
        return 0.5 + 0.45 * (1 - np.exp(-(x - 6.5) / 1.3))

    def beat_curve(self, c):
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 1, 1], x_length=9.6, y_length=4.4, tips=True,
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False)).move_to([-0.9, 0.35, 0])
        yl = label2("ስርጭት", "spread", C_FAITH, 24, 18).next_to(ax.y_axis, UP, buff=0.1)
        xl = label2("ጊዜ", "time", DIM, 22, 18).next_to(ax.x_axis, RIGHT, buff=0.1).shift(DOWN * 0.35)
        T_ = ValueTracker(0.12)
        curve = always_redraw(lambda: ax.plot(self.f, x_range=[0, max(0.12, T_.get_value()), 0.04], color=C_FAITH,
                                              stroke_width=6))
        dot = always_redraw(lambda: Dot(ax.c2p(T_.get_value(), self.f(T_.get_value())), radius=0.09, color=WHITE))
        lv = ValueTracker(self.f(0.12))
        lv.add_updater(lambda m: m.set_value(self.f(T_.get_value())))
        mt = self.meter(lv, C_FAITH, 4.0, vertical=True).move_to([5.9, 0.3, 0])
        self.play(Create(ax), FadeIn(yl), FadeIn(xl), FadeIn(mt), run_time=c.t(0.1))
        self.add(lv, curve, dot)
        self.play(T_.animate.set_value(3.0), run_time=c.t(0.22), rate_func=linear)
        few = plate(label2("ጥቂት የውጭ ነጋዴዎች", "a few foreign merchants", INK, 22, 18)).next_to(ax.c2p(1.5, 0.08), UP, buff=0.3)
        few.align_to(ax.c2p(0.25, 0), LEFT)
        self.play(FadeIn(few, shift=UP * 0.15), run_time=0.35)
        c.until(self.at(c, "የመንግሥት"))
        x3 = ax.c2p(3, 0)
        vline = DashedLine(x3, ax.c2p(3, 1.0), color=C_KING, stroke_width=3)
        vl = label2("የመንግሥት ሃይማኖት", "4th c. · Ezana", C_KING, 22, 18).next_to(vline, UP, buff=0.08)
        x65 = ax.c2p(6.5, 0)
        sline = DashedLine(x65, ax.c2p(6.5, 1.0), color=C_SAINT, stroke_width=3)
        sl = label2("ዘጠኙ ቅዱሳን", "late 5th c.", C_SAINT, 22, 18).next_to(sline, UP, buff=0.08)
        self.sfx("pop", -10)
        self.play(Create(vline), FadeIn(vl), run_time=0.45)
        c.until(self.at(c, "በፍጥነት"))
        self.play(T_.animate.set_value(6.5), Create(sline), FadeIn(sl), run_time=min(1.4, c.left(0.45)), rate_func=linear)
        self.play(T_.animate.set_value(10), run_time=min(1.0, c.left(0.5)), rate_func=linear)
        fast = VGroup(Arrow(ax.c2p(3.6, 0.22), ax.c2p(6.0, 0.62), color=C_ACC, stroke_width=6, buff=0),
                      am("በፍጥነት · faster", 24, color=C_ACC, weight=BOLD))
        fast[1].next_to(fast[0].get_center(), UL, buff=0.15)
        self.sfx("ding", -10)
        self.play(GrowArrow(fast[0]), FadeIn(fast[1]), run_time=max(1 / 30, min(0.6, c.left(0.6))))
        lv.clear_updaters()

    # ------------------------------------------------------------------ B, C, D (YouTube)
    def opt_head(self, letter, text, color):
        chip = self.badge(letter, color=color, size=28)
        t = lat(text, 30, color=color, weight=BOLD)
        g = VGroup(chip, t).arrange(RIGHT, buff=0.3).move_to([0, 2.95, 0])
        g.t = t
        return g

    def strike(self, head):
        ln = Line(head.t.get_left() + LEFT * 0.05, head.t.get_right() + RIGHT * 0.05, color=C_BAD, stroke_width=6)
        x = x_mark(r=0.26).next_to(head, RIGHT, buff=0.3)
        return ln, x

    def beat_persecute(self, c):
        self.clear(c.t(0.05))
        head = self.opt_head("B", "persecution by the state?", C_BAD)
        ch = church(2.2).move_to([0, -1.0, 0])
        cr = crown(1.0).move_to([0, 1.45, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(ch, shift=UP * 0.2), run_time=c.t(0.1))
        arrows = VGroup(*[Arrow(cr.get_bottom() + RIGHT * dx * 0.4, ch.get_top() + RIGHT * dx * 0.9 + UP * 0.1,
                                color=C_BAD, stroke_width=5, buff=0.1) for dx in (-2, -1, 1, 2)])
        q = am("ስደት?", 26, color=C_BAD, weight=BOLD).next_to(arrows, RIGHT, buff=0.3)
        self.play(FadeIn(cr, shift=DOWN * 0.2), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), FadeIn(q),
                  run_time=c.t(0.14))
        c.until(self.at(c, "የነገሥታቱ"))
        kl = label2("የነገሥታቱ ሃይማኖት", "the kings' own religion", C_KING, 28, 20).next_to(cr, RIGHT, buff=0.5)
        self.play(FadeIn(kl, shift=LEFT * 0.2), cr.animate.set_color(C_KING), run_time=c.t(0.1))
        c.until(self.at(c, "ጠበቀው"))
        dome = Arc(radius=2.4, start_angle=0.05, angle=PI - 0.1, stroke_color=C_KING, stroke_width=9)
        dome.move_to([0, ch.get_bottom()[1] + dome.height / 2, 0])
        sh = shield(0.8).move_to([-4.7, -0.6, 0])
        sl = label2("መንግሥቱ ጠበቀው", "protected by the state", C_KING, 26, 20).next_to(sh, DOWN, buff=0.15)
        self.sfx("pop", -8)
        self.play(Create(dome), FadeOut(arrows, shift=UP * 0.3), FadeOut(q), FadeIn(sh, scale=0.5), FadeIn(sl),
                  run_time=c.t(0.14))
        ln, x = self.strike(head)
        self.sfx("pop", -10)
        self.play(Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    def beat_egypt(self, c):
        self.clear(c.t(0.05))
        head = self.opt_head("C", "introduced by Egyptian missionaries and monks?", C_EGY)
        fit(head, 12.4)
        divider = DashedLine([0, 1.9, 0], [0, -2.4, 0], color=DIM)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(divider), run_time=c.t(0.08))
        c.until(self.at(c, "ያስተዋወቀው"))
        lh = label2("ያስተዋወቀው", "introduced by", C_FRU, 28, 20).move_to([-3.4, 1.55, 0])
        fr = person(1.3, C_FRU).move_to([-4.4, -0.3, 0])
        frl = VGroup(lat("Frumentius", 30, color=C_FRU, weight=BOLD), am("ሶርያዊ · Syrian", 24),
                     VGroup(crown(0.3), am("በቤተ መንግሥት", 22, color=C_KING)).arrange(RIGHT, buff=0.12)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(fr, RIGHT, buff=0.35)
        self.sfx("pop", -10)
        self.play(FadeIn(lh), FadeIn(fr, shift=UP * 0.2), FadeIn(frl, shift=LEFT * 0.2), run_time=c.t(0.14))
        c.until(self.at(c, "ግብፅ፣"))
        rh = label2("ግብፅ · Egypt", "Alexandria", C_EGY, 28, 20).move_to([3.4, 1.55, 0])
        mt = mitre(1.1).move_to([2.3, -0.3, 0])
        ml = VGroup(am("ጳጳሱን ሾመች", 28, color=C_EGY, weight=BOLD), lat("consecrated the bishop", 20, color=C_EGY)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(mt, RIGHT, buff=0.35)
        self.sfx("pop", -10)
        self.play(FadeIn(rh), FadeIn(mt, scale=0.5), FadeIn(ml, shift=LEFT * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ብቻ"))
        only = self.badge("ብቻ · only", color=C_EGY, size=24).next_to(ml, DOWN, buff=0.25).align_to(ml, LEFT)
        ln, x = self.strike(head)
        self.sfx("pop", -10)
        self.play(FadeIn(only, scale=0.6), run_time=0.3)
        self.play(Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    def beat_kings(self, c):
        self.clear(c.t(0.05))
        head = self.opt_head("D", "weakened the power of the kings?", C_BAD)
        pw = ValueTracker(0.45)
        mt = self.meter(pw, C_KING, 3.8, vertical=True, head=("የንጉሡ ሥልጣን", "royal power"))
        mt.shift(np.array([-4.3, -0.6, 0]) - mt.frame.get_center())
        mt[2].next_to(mt.frame, UP, buff=0.15)
        cr = crown(0.55).next_to(mt[2], UP, buff=0.1)
        down = VGroup(Arrow(UP * 0.6, DOWN * 0.6, color=C_BAD, stroke_width=7, buff=0),
                      lat("weaker?", 22, color=C_BAD)).arrange(DOWN, buff=0.08).next_to(mt.frame, RIGHT, buff=0.35)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(mt), FadeIn(cr), FadeIn(down), run_time=c.t(0.12))
        c.until(self.at(c, "ቤተ ክርስቲያን"))
        ch = church(1.3).move_to([0.3, -0.4, 0])
        kc = crown(0.9).move_to([3.4, -0.2, 0])
        link = VGroup(Line(ch.get_right() + RIGHT * 0.15, kc.get_left() + LEFT * 0.15, color=C_KING, stroke_width=6),
                      am("ተባበሩ · allied", 22, color=C_KING, weight=BOLD))
        link[1].next_to(link[0], UP, buff=0.12)
        self.sfx("pop", -10)
        self.play(FadeIn(ch, shift=UP * 0.2), FadeIn(kc, shift=UP * 0.2), Create(link[0]), FadeIn(link[1]),
                  run_time=c.t(0.14))
        cn = self.make_coin(0.6, "cross").next_to(kc, DOWN, buff=0.35)
        cl = am("መስቀል በሳንቲሙ", 20, color=GOLD_C).next_to(cn, DOWN, buff=0.1)
        self.play(FadeIn(cn, scale=0.5), FadeIn(cl), run_time=c.t(0.08))
        c.until(self.at(c, "አጠናከረች"))
        up = VGroup(Arrow(DOWN * 0.6, UP * 0.6, color=C_KING, stroke_width=7, buff=0),
                    lat("stronger", 22, color=C_KING, weight=BOLD)).arrange(DOWN, buff=0.08).move_to(down)
        self.sfx("ding", -10)
        self.frozen(mt, FadeOut(down), FadeIn(up), run_time=0.3)
        self.play(pw.animate.set_value(0.92), run_time=min(1.0, c.left(0.45)))
        ln, x = self.strike(head)
        self.play(Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.6))))

    # ------------------------------------------------------------------ TikTok beats
    def beat_tt_story(self, c):
        m = self.build_map()
        aks = self.place("aksum", "Aksum", C_KING, 20, LEFT, r=0.08)
        tyre = self.place("tyre", "Tyre", C_FRU, 18, LEFT)
        self.play(FadeIn(m.sea), DrawBorderThenFill(m.land), FadeIn(aks), FadeIn(tyre), run_time=c.t(0.08))
        sea = m.line(SEA_LEG, C_FRU, 3)
        land = DashedVMobject(m.line(LAND_LEG, C_FRU, 3), num_dashes=8)
        inland = m.line(INLAND, C_FRU, 4)
        sh = ship(0.18).move_to(sea.get_start()).set_z_index(7)
        fl = plate(VGroup(person(0.4, C_FRU), lat("Frumentius", 20, color=C_FRU, weight=BOLD)).arrange(RIGHT, buff=0.1))
        fl.move_to(m.ll(45.5, 26.0))
        self.play(Create(land), FadeIn(sh), FadeIn(fl), run_time=c.t(0.06))
        self.play(MoveAlongPath(sh, sea, rate_func=smooth), run_time=c.t(0.16))
        self.play(FadeOut(sh), Create(inland), run_time=c.t(0.05))
        glow = Circle(radius=0.3, fill_color=C_KING, fill_opacity=0.35, stroke_color=C_KING, stroke_width=3).move_to(
            m.ll(*PLACES["aksum"])).set_z_index(5)
        self.sfx("ding", -12)
        self.play(FadeIn(glow, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ኢዛናም"))
        cn = self.make_coin(0.75, "crescent").move_to([-2.0, -1.3, 0])
        lab = label2("ንጉሥ ኢዛና", "King Ezana · 4th c.", C_KING, 28, 20).move_to([0.9, -0.85, 0])
        self.play(DrawBorderThenFill(cn), FadeIn(lab), run_time=c.t(0.08))
        c.until(self.at(c, "የመንግሥት"))
        cn = self.flip_coin(cn, "cross", 0.6)
        stamp = self.badge("STATE RELIGION", color=C_KING, size=24).rotate(0.05).move_to([0.9, -1.75, 0]).set_z_index(12)
        self.sfx("pop", -4)
        self.play(FadeIn(stamp, scale=2.0), glow.animate.set_fill(C_FAITH, 0.5).set_stroke(C_FAITH),
                  Flash(cn, color=C_FAITH, flash_radius=0.95, line_length=0.2), run_time=0.4)
        self.wait(max(0, c.left(0.95)))

    def beat_tt_spread(self, c):
        self.beat_spread(c, keys=("ከቤተ", "መኳንንት", "ከተሞች", "ገጠር"), levels=(0.15, 0.32, 0.5, 0.65), last_frac=0.4)

    def beat_tt_others(self, c):
        rows = VGroup()
        items = (("B", shield(0.5), "መንግሥቱ አላሳደደውም", "protected, not persecuted", C_KING),
                 ("C", mitre(0.55), "ግብፅ ጳጳሱን ብቻ ሾመች", "Egypt: consecration only", C_EGY),
                 ("D", VGroup(crown(0.45), Arrow(DOWN * 0.3, UP * 0.3, color=C_KING, stroke_width=6, buff=0)
                              ).arrange(RIGHT, buff=0.08), "ሥልጣኑን አጠናከረ", "royal power grew", C_KING))
        for i, (letter, icon, a, e, col) in enumerate(items):
            box = RoundedRectangle(corner_radius=0.14, width=6.3, height=1.25, stroke_color=col, stroke_width=3,
                                   fill_color=C_CARD, fill_opacity=1).move_to([-0.3, 3.55 - i * 1.45, 0])
            lt = lat(letter, 36, color=C_ACCENT, weight=BOLD).move_to(box.get_left() + RIGHT * 0.35)
            icon.scale_to_fit_height(0.75).next_to(lt, RIGHT, buff=0.3)
            txt = VGroup(am(a, 26, color=col, weight=BOLD), lat(e, 18, color=DIM)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            avail = box.get_right()[0] - 0.75 - (icon.get_right()[0] + 0.25)
            if txt.width > avail:
                txt.scale_to_fit_width(avail)
            txt.next_to(icon, RIGHT, buff=0.25)
            x = x_mark(r=0.2).move_to(box.get_right() + LEFT * 0.38).set_z_index(10)
            rows.add(VGroup(box, lt, icon, txt, x))
        for i, r in enumerate(rows):
            c.until(c.onset(i, 0.05 + 0.3 * i) - 0.05)
            self.sfx("pop", -12)
            self.play(FadeIn(VGroup(*r[:4]), shift=RIGHT * 0.3), run_time=min(0.4, c.t(0.06)))
            self.play(FadeIn(r[4], scale=0.5), run_time=0.25)
        self.wait(max(0, c.left(0.3)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = am("Aksum: ክርስትና ከላይ ወደ ታች ተስፋፋ", 32, color=C_FAITH, weight=BOLD)
        l2 = VGroup(crown(0.35), am("ንጉሡ (Ezana) → መኳንንት → ሕዝቡ", 30)).arrange(RIGHT, buff=0.25)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "በአክሱም"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ከንጉሡ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(content[1], color=C_FAITH), run_time=max(1 / 30, c.left(0.6)))


GOLD_C = "#E8B931"
VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": "መንግሥቱ ጠበቀው · protected", "C": "Frumentius (Syrian)", "D": "ሥልጣኑ ጨመረ · stronger"}


# =============================================================== YouTube 16:9
class YouTube(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("true",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "በአክሱም"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "ትክክል"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.show_opts(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("opts2", subtitle=False) as c:
            self.show_opts(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.drop(getattr(self, "not_box", None), rt=0.2)
            self.beat_trap(c)
        with self.cue("voyage") as c:
            self.clear(c.t(0.05))
            self.beat_voyage(c)
        with self.cue("court") as c:
            self.beat_court(c)
        with self.cue("ezana") as c:
            self.beat_ezana(c)
        with self.cue("salama") as c:
            self.beat_salama(c)
        with self.cue("spread") as c:
            self.clear(c.t(0.05))
            self.beat_spread(c)
        with self.cue("saints") as c:
            self.beat_saints(c)
        with self.cue("curve") as c:
            self.clear(c.t(0.05))
            self.beat_curve(c)
        with self.cue("persecute") as c:
            self.beat_persecute(c)
        with self.cue("egypt") as c:
            self.beat_egypt(c)
        with self.cue("kings") as c:
            self.beat_kings(c)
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
            self.beat_recap(c, ["Ezana → የመንግሥት ሃይማኖት",
                                "Frumentius → አስተዋወቀ",
                                "Nine Saints → ግዕዝ · ገዳማት"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 7, "እስልምናና የቅድመ እስልምና ዓረቦች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q06):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("true",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "ትክክል"))
            self.play(Circumscribe(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC), run_time=c.t(0.1))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_story") as c:
            self.clear(c.t(0.04))
            self.beat_tt_story(c)
        with self.cue("tt_spread") as c:
            self.clear(c.t(0.04))
            self.beat_tt_spread(c)
        with self.cue("tt_others") as c:
            self.clear(c.t(0.04))
            self.beat_tt_others(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
