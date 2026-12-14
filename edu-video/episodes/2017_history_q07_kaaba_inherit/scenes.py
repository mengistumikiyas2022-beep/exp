"""2017 E.C. History · Question 7 — which practice did Islam inherit from pre-Islamic Arab communities?
Respect for the Kaaba (C).

No key is published for this paper; answer determined independently (see question.md, "Answer check").
What the animation shows:
    * hook: two equal, uncoloured cards — the Kaaba and a calendar page with a "?" — which one was inherited?
    * the trap: the month names (Ramadan …) are older than Islam → D. But from WHEN are the years counted?
    * MAP: before Islam the Kaaba in Mecca was already the shrine of all the Arab tribes; tents across the peninsula
      send yearly pilgrimage arrows to Mecca, a live counter of tribes arriving
    * 630 AD: Mecca taken — the ring of stone idols around the Kaaba falls (live idol counter 14 → 0), the Kaaba
      itself stays and glows: KEPT
    * today: prayer arrows from every side point to the Kaaba (qibla), pilgrims circle it (tawaf), and a
      continuity bar: the Kaaba's line runs unbroken from before Islam to today, the idols' line stops at 630
    * D: a time line 600 → 650 AD; the lunar month crescents are old (grey) but the year count starts new at 622,
      the Hijra (Mecca → Medina arrow on a mini map); live readouts AD and Hijri year (1, 2, 3 …)
    * A: "religion" and "state" circles slide together and merge in Medina → united, not separated
    * B: tents raiding each other (red arrows, crossed swords, a low peace meter); Islam's brotherhood ring (ummah)
      replaces it — something NEW, not inherited
Colours: Kaaba / continuity gold, idols stone grey, tribes orange, Hijri time blue, religion violet, state pink,
ummah teal; wrong red. The Prophet is never drawn (text only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_HIJRI, C_IDOL, C_KAABA, C_STATE, C_TRIBE, C_UMMAH, HIJRA, PLACES, TRIBES,  # noqa: E402
                        ArabiaMap, calendar_page, crescent, idol, kaaba, person, swords, tent)

Q = json.loads((HERE / "script.json").read_text())["question"]
C_GOV = "#F472B6"    # the state (A)

if PORTRAIT:
    H = dict(title_y=4.7, cards=(np.array([-0.3, 2.45, 0]), np.array([-0.3, -0.4, 0])), card_w=6.3, card_h=2.5)
else:
    H = dict(title_y=3.0, cards=(np.array([-3.35, -0.2, 0]), np.array([3.35, -0.2, 0])), card_w=6.1, card_h=2.6)


def label2(a, e, color, sa=30, se=22, buff=0.06):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=color)).arrange(DOWN, buff=buff)


def plate(m, color="#0B0E13", op=0.85):
    return VGroup(BackgroundRectangle(m, color=color, fill_opacity=op, buff=0.06), m)


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def live(self, label, fn, color, size=30, lab_color=None):
        """'<label> 12' with a live integer from fn()."""
        lab = am(label, size, color=lab_color or color, weight=BOLD)
        num = DecimalNumber(fn(), num_decimal_places=0, font_size=round(size * 1.9), color=color)
        num.next_to(lab, RIGHT, buff=0.2)

        def upd(m):
            m.set_value(fn())
            m.next_to(lab, RIGHT, buff=0.2)
            for s in m.get_family():
                s.set_z_index(20)
        num.add_updater(upd)
        g = VGroup(lab, num).set_z_index(20)
        g.num = num
        return g

    def opt_head(self, letter, text, color, y=None):
        chip = self.badge(letter, color=color, size=28)
        t = lat(text, 30 if not PORTRAIT else 24, color=color, weight=BOLD)
        g = VGroup(chip, t).arrange(RIGHT, buff=0.3)
        fit(g, L["max_w"] - 0.8)
        g.move_to([L["cx"], y if y is not None else (2.95 if not PORTRAIT else 4.7), 0])
        g.t = t
        return g

    def strike(self, head):
        ln = Line(head.t.get_left() + LEFT * 0.05, head.t.get_right() + RIGHT * 0.05, color=C_BAD, stroke_width=6)
        x = x_mark(r=0.24).next_to(head, RIGHT, buff=0.25)
        return ln, x

    def shrine(self, center, s, radius, n=14, squash=0.78, idol_s=0.8):
        """the Kaaba with a ring of stone idols around it."""
        k = kaaba(s).move_to(center)
        idols = VGroup()
        for a in np.linspace(PI / 2, PI / 2 + TAU, n, endpoint=False):
            p = center + np.array([np.cos(a) * radius, np.sin(a) * radius * squash, 0])
            idols.add(idol(idol_s).move_to(p))
        return k, idols

    def topple(self, idols, counter, rt):
        """idols fall one after another while the live counter runs down to 0."""
        anims = []
        for d in idols:
            side = 1 if d.get_x() >= idols.get_x() else -1
            anims.append(d.animate.rotate(-side * PI / 2).shift(DOWN * 0.25 + RIGHT * side * 0.15).set_opacity(0))
        self.play(LaggedStart(*anims, lag_ratio=0.06), counter.animate.set_value(0), run_time=rt)
        self.remove(idols)

    # ------------------------------------------------------------------ hook
    def hook_card(self, icon, text, pos):
        W, Hh = H["card_w"], H["card_h"]
        box = RoundedRectangle(corner_radius=0.18, width=W, height=Hh, stroke_color=INK, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        icon.scale_to_fit_height(Hh - 0.75)
        icon.move_to(box.get_left() + RIGHT * (0.35 + icon.width / 2))
        q = lat("?", 64, color=C_ACC, weight=BOLD).move_to(box.get_right() + LEFT * 0.5)
        t = am(text, 32 if PORTRAIT else 34, weight=BOLD)
        avail = q.get_left()[0] - icon.get_right()[0] - 0.4
        if t.width > avail:
            t.scale_to_fit_width(avail)
        t.move_to([(icon.get_right()[0] + q.get_left()[0]) / 2, box.get_y(), 0])
        g = VGroup(box, icon, t, q).move_to(pos)
        g.q = q
        return g

    def beat_hook(self, c):
        title = am("እስልምና ከቀደሙት ዓረቦች ምን ወረሰ?", L["title"] - 16, weight=BOLD).move_to([L["cx"], H["title_y"], 0])
        fit(title)
        k = kaaba(1.0)
        cal = VGroup(calendar_page(1.0, "?", color="#94A3B8"), crescent(0.28).shift(RIGHT * 0.62 + UP * 0.45))
        left = self.hook_card(k, "ካዕባን ማክበር", H["cards"][0])
        right = self.hook_card(cal, "የዘመን አቆጣጠር", H["cards"][1])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=min(0.8, c.t(0.1)))
        c.until(self.at(c, "ካዕባን"))
        self.sfx("pop", -10)
        self.play(FadeIn(left, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(right, shift=UP * 0.3), run_time=min(0.5, c.t(0.08)))
        self.play(Wiggle(left.q), Wiggle(right.q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, left, right)

    # ------------------------------------------------------------------ question card
    def show_opts(self, c, pairs):
        for i, mk in pairs:
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.35, c.left(0.3)))
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_HIJRI, width=5), run_time=c.t(0.08))
        c.until(self.at(c, "የወር"))
        chip1 = self.row_chip(3, [crescent(0.16), am("የወር ስሞቹ (Ramadan…) ጥንታዊ ናቸው", 24, color=C_HIJRI, weight=BOLD)],
                              color=C_HIJRI, cover=0.6)
        self.sfx("pop", -10)
        self.play(D.animate.set_opacity(0.6), FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(3, [am("ዓመታቱ ከመቼ ይቆጠራሉ?", 24, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.6)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.1))
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ the Kaaba before Islam (YouTube)
    def beat_kaaba(self, c):
        m = ArabiaMap(5.6).move_to([-3.7, 0.2, 0])
        head = label2("ከእስልምና በፊት", "pre-Islamic Arabia", C_TRIBE, 30, 20).next_to(m, UP, buff=0.12)
        self.play(FadeIn(m.sea), DrawBorderThenFill(m.land), FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.1))
        tents = VGroup(*[tent(0.42).move_to(m.ll(*p)) for p in TRIBES]).set_z_index(5)
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in tents], lag_ratio=0.1), run_time=c.t(0.1))
        c.until(self.at(c, "በመካ"))
        mk = m.ll(*PLACES["mecca"])
        dot = Dot(mk, radius=0.09, color=C_KAABA).set_z_index(7)
        ml = plate(lat("Mecca · መካ", 20, color=C_KAABA, weight=BOLD)).next_to(dot, LEFT, buff=0.1).set_z_index(7)
        self.sfx("pop", -10)
        self.play(FadeIn(dot, scale=0.4), FadeIn(ml), Flash(dot, color=C_KAABA, flash_radius=0.3, line_length=0.15),
                  run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ካዕባ፣"))
        k = kaaba(2.2).move_to([3.4, 1.05, 0])
        kl = label2("ካዕባ", "the Kaaba · Mecca", C_KAABA, 34, 22).next_to(k, DOWN, buff=0.25)
        link = DashedLine(dot.get_center(), k.get_left() + LEFT * 0.15, color=C_KAABA, stroke_width=3)
        self.sfx("ding", -10)
        self.play(FadeIn(k, shift=UP * 0.3), FadeIn(kl), Create(link), run_time=c.t(0.1))
        c.until(self.at(c, "የጎሳዎቹ"))
        holy = self.badge("የጎሳዎቹ ሁሉ ቅዱስ ስፍራ", color=C_KAABA, size=24).next_to(kl, DOWN, buff=0.25)
        self.play(FadeIn(holy, scale=0.7), *[t[0].animate.set_stroke(C_KAABA, 3) for t in tents], run_time=min(0.6, c.t(0.1)))
        c.until(self.at(c, "በየዓመቱም"))
        n = ValueTracker(0)
        cnt = self.live("ወደ መካ ለሐጅ የመጡ ጎሳዎች:", lambda: n.get_value(), C_TRIBE, 24).next_to(holy, DOWN, buff=0.3)
        fit(cnt, 5.6)
        self.add(cnt)
        arrows = VGroup(*[Arrow(t.get_center(), mk, buff=0.12, color=C_TRIBE, stroke_width=4,
                                max_tip_length_to_length_ratio=0.18) for t in tents]).set_z_index(6)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.12), n.animate.set_value(len(tents)),
                  run_time=max(0.4, c.left(0.7)), rate_func=linear)
        self.play(Flash(k, color=C_KAABA, flash_radius=1.5, num_lines=16), run_time=max(1 / 30, min(0.5, c.left(0.9))))
        cnt.num.clear_updaters()

    # ------------------------------------------------------------------ 630: idols out, Kaaba kept (YouTube)
    def beat_conquest(self, c):
        ctr = np.array([-0.6, 0.35, 0])
        k, idols = self.shrine(ctr, 1.9, 2.35)
        yr = self.badge("630 AD", color=C_ACCENT, size=28).move_to([-5.6, 2.9, 0])
        self.play(FadeIn(k, scale=0.8), LaggedStart(*[FadeIn(d, scale=0.5) for d in idols], lag_ratio=0.05),
                  FadeIn(yr), run_time=c.t(0.14))
        n = ValueTracker(len(idols))
        cnt = self.live("ጣዖታት · idols:", lambda: n.get_value(), C_IDOL, 28).move_to([4.9, 0.9, 0])
        self.add(cnt)
        c.until(self.at(c, "ነቢዩ"))
        took = plate(am("ነቢዩ መሐመድ መካን ያዙ", 30, color=INK, weight=BOLD)).move_to([1.2, 2.95, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(took, shift=DOWN * 0.2), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "ተወገዱ"))
        self.sfx("pop", -8)
        self.play(*[d.animate.set_color(C_BAD) for d in idols], run_time=0.2)
        self.topple(idols, n, min(1.6, max(0.4, self.at(c, "ካዕባው ግን") - c.elapsed - 0.1)))
        c.until(self.at(c, "ካዕባው ግን"))
        kept = self.badge("ካዕባው ቀረ · KEPT", color=C_KAABA, size=30).move_to([4.6, -0.4, 0]).set_z_index(12)
        halo = Circle(radius=1.6, fill_color=C_KAABA, fill_opacity=0.18, stroke_color=C_KAABA, stroke_width=4).move_to(k)
        self.sfx("ding", -8)
        self.add(halo, k)
        self.play(FadeIn(halo, scale=0.6), Flash(k, color=C_KAABA, flash_radius=1.8, num_lines=18),
                  FadeIn(kept, scale=1.6), run_time=min(0.7, c.left(0.5)))
        self.play(Wiggle(kept, scale_value=1.05), run_time=max(1 / 30, c.left(0.7)))
        cnt.num.clear_updaters()

    # ------------------------------------------------------------------ qibla + hajj + continuity (YouTube)
    def beat_qibla(self, c):
        lc, rc = np.array([-3.6, 0.55, 0]), np.array([3.4, 0.55, 0])
        k1 = kaaba(1.15).move_to(lc)
        ql = label2("ቂብላ · Qibla", "prayer faces the Kaaba", C_KAABA, 28, 20).move_to([lc[0], 3.05, 0])
        figs, arrs = VGroup(), VGroup()
        for a in np.linspace(0, TAU, 10, endpoint=False):
            p = lc + np.array([np.cos(a) * 2.25, np.sin(a) * 1.65, 0])
            f = person(0.36, C_UMMAH).move_to(p)
            figs.add(f)
            arrs.add(Arrow(p, lc, buff=0.62, color=C_KAABA, stroke_width=4, max_tip_length_to_length_ratio=0.25))
        self.play(FadeIn(k1, scale=0.7), FadeIn(ql), run_time=c.t(0.08))
        c.until(self.at(c, "ወደ ካዕባ"))
        self.play(LaggedStart(*[FadeIn(f, scale=0.5) for f in figs], lag_ratio=0.06), run_time=c.t(0.1))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.05), run_time=c.t(0.1))
        c.until(self.at(c, "ሐጅም"))
        k2 = kaaba(1.15).move_to(rc)
        hl = label2("ሐጅ · Hajj", "circling the Kaaba (tawaf)", C_KAABA, 28, 20).move_to([rc[0], 3.05, 0])
        ang = ValueTracker(0.0)

        def ring():
            g = VGroup()
            for r, n, sp in ((1.25, 12, 1.0), (1.75, 16, 0.8)):
                for j in range(n):
                    a = ang.get_value() * sp + TAU * j / n
                    g.add(Dot(rc + np.array([np.cos(a) * r, np.sin(a) * r * 0.62, 0]), radius=0.06, color=C_UMMAH))
            return g
        dots = always_redraw(ring)
        self.play(FadeIn(k2, scale=0.7), FadeIn(hl), run_time=min(0.5, c.t(0.06)))
        self.add(dots)
        self.add(k2)
        to = self.at(c, "ይህ ከጥንት")
        self.play(ang.animate.set_value(2.2), run_time=max(0.4, to - c.elapsed), rate_func=linear)
        # continuity bar: the Kaaba's line runs on, the idols' line stops at 630
        y0, x0, x1 = -2.05, -6.2, 6.2
        xs = x0 + (x1 - x0) * 0.42
        gold = Line([x0, y0, 0], [x1, y0, 0], color=C_KAABA, stroke_width=10)
        grey = Line([x0, y0 - 0.32, 0], [xs, y0 - 0.32, 0], color=C_IDOL, stroke_width=6)
        xm = x_mark(r=0.15).move_to([xs + 0.2, y0 - 0.32, 0])
        lb = VGroup(am("ከእስልምና በፊት", 24, color=INK), lat("630 AD", 22, color=INK), am("ዛሬ · today", 24, color=INK))
        lb[0].next_to(gold.get_start(), UP, buff=0.1).align_to(gold, LEFT)
        lb[1].next_to([xs, y0, 0], UP, buff=0.1)
        lb[2].next_to(gold.get_end(), UP, buff=0.1).align_to(gold, RIGHT)
        tag = VGroup(check_mark(r=0.15), am("ካዕባ · ቀጠለ", 26, color=C_KAABA, weight=BOLD)).arrange(RIGHT, buff=0.12)
        tag.next_to(lb[2], LEFT, buff=0.5)
        self.sfx("pop", -10)
        self.play(Create(gold), Create(grey), FadeIn(lb), ang.animate.set_value(3.0), run_time=min(1.0, c.left(0.4)),
                  rate_func=linear)
        self.play(FadeIn(xm, scale=0.5), FadeIn(tag), ang.animate.set_value(3.6), run_time=max(1 / 30, c.left(0.85)),
                  rate_func=linear)

    # ------------------------------------------------------------------ D: the Hijri count is new
    def build_timeline(self, length, center, fs):
        nl = NumberLine(x_range=[600, 650, 10], length=length, color=DIM, include_numbers=False, stroke_width=4,
                        include_tip=False).move_to(center)
        nums = VGroup(*[lat(str(v), fs, color=DIM).next_to(nl.n2p(v), DOWN, buff=0.15) for v in range(600, 651, 10)])
        unit = lat("AD", fs, color=DIM).next_to(nl, RIGHT, buff=0.2)
        moons = VGroup(*[crescent(0.12, "#94A3B8").move_to(nl.n2p(v) + UP * 0.55) for v in np.arange(601, 650, 4)])
        ml = am("የጨረቃ ወራት (ስሞቹ ጥንታዊ)", fs, color="#94A3B8").next_to(moons, UP, buff=0.12)
        return nl, nums, unit, moons, ml

    def beat_calendar(self, c, tt=False):
        if tt:
            head = self.opt_head("D", "ወጥመድ · trap", C_HIJRI, y=4.75)
            nl_len, nl_c, fs = 5.6, np.array([-0.5, 1.9, 0]), 18
            mp_w, mp_c = 3.0, np.array([-0.3, -1.25, 0])
            ro_y = 3.65
        else:
            head = self.opt_head("D", "The system of counting time?", C_HIJRI)
            nl_len, nl_c, fs = 8.0, np.array([-1.95, -0.55, 0]), 22
            mp_w, mp_c = 3.2, np.array([4.85, -0.2, 0])
            ro_y = 1.85
        nl, nums, unit, moons, ml = self.build_timeline(nl_len, nl_c, fs)
        yr = ValueTracker(600)
        ptr = always_redraw(lambda: VGroup(
            Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI).move_to(
                nl.n2p(yr.get_value()) + UP * 0.22)))
        fill = always_redraw(lambda: Line(nl.n2p(622), nl.n2p(max(622.01, yr.get_value())), color=C_HIJRI,
                                          stroke_width=10) if yr.get_value() > 622 else VMobject())
        ad = self.live("AD", lambda: yr.get_value(), INK, 30 if not tt else 26)
        hj = self.live("ሂጅራ ዓመት", lambda: 0 if yr.get_value() < 622 else int((yr.get_value() - 622) * 1.0307) + 1,
                       C_HIJRI, 30 if not tt else 26)
        ros = VGroup(ad, hj).arrange(RIGHT, buff=0.8).move_to([nl_c[0], ro_y, 0])
        hj.set_opacity(0.25)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(nl), FadeIn(nums), FadeIn(unit), run_time=c.t(0.1))
        self.add(fill, ptr, ros)
        self.play(LaggedStart(*[FadeIn(mo, scale=0.4) for mo in moons], lag_ratio=0.08), FadeIn(ml),
                  run_time=min(0.8, c.t(0.12)))
        c.until(self.at(c, "የሂጅራ"))
        mp = ArabiaMap(mp_w).move_to(mp_c)
        mk, md = mp.ll(*PLACES["mecca"]), mp.ll(*PLACES["medina"])
        pl = VGroup(Dot(mk, radius=0.06, color=C_KAABA), Dot(md, radius=0.06, color=C_HIJRI),
                    plate(lat("Mecca", 16, color=C_KAABA, weight=BOLD)).next_to(mk, LEFT, buff=0.06),
                    plate(lat("Medina", 16, color=C_HIJRI, weight=BOLD)).next_to(md, LEFT, buff=0.06)).set_z_index(7)
        self.play(FadeIn(mp), FadeIn(pl), run_time=min(0.6, c.t(0.08)))
        t1 = self.at(c, "ስድስት") if not tt else self.at(c, "በስድስት")
        self.play(yr.animate.set_value(622), run_time=max(0.3, t1 - c.elapsed - 0.5), rate_func=smooth)
        path = mp.line(HIJRA, C_HIJRI, 5).set_z_index(8)
        star = Star(n=5, outer_radius=0.2, fill_color=C_HIJRI, fill_opacity=1, stroke_width=0).move_to(nl.n2p(622))
        sl = label2("622 · ሂጅራ", "year 1 of the Hijri count", C_HIJRI, 24 if not tt else 22, 18 if not tt else 16)
        sl.next_to(star, DOWN, buff=0.75 if not tt else 0.7)
        self.sfx("ding", -8)
        self.play(Create(path), FadeIn(star, scale=0.4), FadeIn(sl, shift=UP * 0.2), hj.animate.set_opacity(1),
                  run_time=0.5)
        self.play(yr.animate.set_value(650), run_time=max(0.3, c.left(0.55)), rate_func=linear)
        new = self.badge("አዲስ · NEW", color=C_HIJRI, size=24)
        new.next_to(ros, RIGHT, buff=0.4) if not tt else new.next_to(sl, RIGHT, buff=0.3)
        ln, x = self.strike(head)
        self.sfx("pop", -10)
        self.play(FadeIn(new, scale=0.6), Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.7))))
        ad.num.clear_updaters()
        hj.num.clear_updaters()

    # ------------------------------------------------------------------ A: religion and state united
    def beat_state(self, c):
        self.clear(c.t(0.05))
        head = self.opt_head("A", "Separation of religion and state?", C_BAD)
        r = 1.45
        rel = VGroup(Circle(radius=r, fill_color=C_STATE, fill_opacity=0.25, stroke_color=C_STATE, stroke_width=5),
                     label2("ሃይማኖት", "religion", C_STATE, 30, 22)).move_to([-3.0, -0.1, 0])
        gov = VGroup(Circle(radius=r, fill_color=C_GOV, fill_opacity=0.25, stroke_color=C_GOV, stroke_width=5),
                     label2("መንግሥት", "state", C_GOV, 30, 22)).move_to([3.0, -0.1, 0])
        gap = VGroup(DashedLine(UP * 1.3, DOWN * 1.3, color=C_BAD), lat("separate?", 22, color=C_BAD)).move_to([0, -0.1, 0])
        gap[1].next_to(gap[0], UP, buff=0.1)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(rel), FadeIn(gov), FadeIn(gap), run_time=c.t(0.12))
        c.until(self.at(c, "በመዲና"))
        md = self.badge("መዲና · Medina, 622–632", color=C_HIJRI, size=24).move_to([-4.6, 1.75, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(md, shift=DOWN * 0.2), run_time=min(0.4, c.t(0.06)))
        c.until(self.at(c, "የሃይማኖትም"))
        lead = plate(am("ነቢዩ፦ የሁለቱም መሪ", 26, color=INK, weight=BOLD)).move_to([4.6, 1.2, 0])
        self.play(FadeOut(gap), rel[0].animate.move_to([-0.75, -0.1, 0]), gov[0].animate.move_to([0.75, -0.1, 0]),
                  rel[1].animate.move_to([-1.3, -0.1, 0]), gov[1].animate.move_to([1.3, -0.1, 0]), FadeIn(lead),
                  run_time=min(1.2, c.t(0.18)))
        c.until(self.at(c, "ሁለቱ ተዋሐዱ"))
        one = Circle(radius=2.05, stroke_color=C_GOOD, stroke_width=6).move_to([0, -0.1, 0])
        un = self.badge("ተዋሐዱ · united", color=C_GOOD, size=26).move_to([4.6, -0.6, 0])
        self.sfx("ding", -10)
        self.play(Create(one), FadeIn(un, scale=0.6), run_time=min(0.7, c.left(0.4)))
        ln, x = self.strike(head)
        self.sfx("pop", -10)
        self.play(Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.7))))

    # ------------------------------------------------------------------ B: raids, then brotherhood (new)
    def meter(self, tracker, color, length, head):
        frame = RoundedRectangle(corner_radius=0.1, width=0.6, height=length, stroke_color=INK, stroke_width=3)

        def fill():
            v = min(1.0, max(0.0, tracker.get_value()))
            col = interpolate_color(ManimColor(C_BAD), ManimColor(color), v)
            r = Rectangle(width=0.46, height=max(0.01, (length - 0.14) * v), fill_color=col, fill_opacity=1, stroke_width=0)
            r.move_to(frame.get_bottom() + UP * (0.07 + r.height / 2))
            return r
        bar = always_redraw(fill)
        lbl = label2(head[0], head[1], INK, 24, 18).next_to(frame, UP, buff=0.15)
        g = VGroup(frame, bar, lbl)
        g.frame = frame
        return g

    def beat_raids(self, c):
        self.clear(c.t(0.05))
        head = self.opt_head("B", "Peaceful relations with neighbors?", C_BAD)
        ctr, R = np.array([-1.4, -0.2, 0]), 1.95
        pts = [ctr + np.array([np.cos(a) * R * 1.25, np.sin(a) * R * 0.95, 0])
               for a in np.linspace(PI / 2, PI / 2 + TAU, 6, endpoint=False)]
        tents = VGroup(*[tent(0.95).move_to(p) for p in pts])
        peace = ValueTracker(0.12)
        mt = self.meter(peace, C_UMMAH, 3.6, ("ሰላም", "peace"))
        mt.shift(np.array([4.6, -0.6, 0]) - mt.frame.get_center())
        before = self.badge("ከእስልምና በፊት", color=C_TRIBE, size=24).move_to([-5.6, 2.1, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(t, scale=0.5) for t in tents], lag_ratio=0.1),
                  FadeIn(mt), run_time=c.t(0.14))
        c.until(self.at(c, "ከእስልምና በፊት"))
        self.play(FadeIn(before, shift=RIGHT * 0.2), run_time=min(0.4, c.t(0.06)))
        c.until(self.at(c, "ይዋጉና"))
        raids = VGroup()
        for i in range(6):
            a, b = pts[i], pts[(i + 2) % 6] if i % 2 == 0 else pts[(i + 1) % 6]
            raids.add(CurvedArrow(a + (b - a) * 0.18, a + (b - a) * 0.82, angle=-0.6, color=C_BAD, stroke_width=5))
        sw = swords(1.5).move_to(ctr)
        rl = plate(am("ጦርነትና ዘረፋ · raids", 26, color=C_BAD, weight=BOLD)).next_to(before, DOWN, buff=0.2)
        rl.align_to(before, LEFT)
        self.sfx("whoosh", -10)
        self.play(LaggedStart(*[Create(r) for r in raids], lag_ratio=0.12), FadeIn(sw, scale=0.5), FadeIn(rl),
                  run_time=min(1.2, c.t(0.16)))
        self.play(Wiggle(sw), run_time=min(0.5, c.t(0.05)))
        c.until(self.at(c, "እስልምና፣ ይህንን"))
        ring = Ellipse(width=R * 2.5, height=R * 1.9, stroke_color=C_UMMAH, stroke_width=8).move_to(ctr)
        ul = label2("ኡማ · ummah", "brotherhood of believers", C_UMMAH, 28, 20).move_to(ctr + UP * 0.2)
        self.play(FadeOut(raids), FadeOut(sw), FadeOut(rl), FadeOut(before), run_time=min(0.4, c.t(0.06)))
        new = self.badge("አዲስ · NEW, not inherited", color=C_UMMAH, size=22).move_to(ctr + DOWN * 0.95)
        self.sfx("ding", -10)
        self.add(ring, tents)
        self.frozen(mt, Create(ring), FadeIn(ul), *[t[0].animate.set_stroke(C_UMMAH, 4) for t in tents],
                    run_time=min(1.0, c.left(0.4)))
        self.play(peace.animate.set_value(0.85), FadeIn(new, scale=0.6), run_time=min(0.8, c.left(0.5)))
        ln, x = self.strike(head)
        self.sfx("pop", -10)
        self.play(Create(ln), FadeIn(x, scale=0.5), run_time=max(1 / 30, min(0.6, c.left(0.7))))

    # ------------------------------------------------------------------ TikTok: the Kaaba kept
    def beat_tt_kaaba(self, c):
        ctr = np.array([-0.3, 2.45, 0])
        k, idols = self.shrine(ctr, 1.7, 2.2, n=12, squash=0.85, idol_s=0.75)
        head = am("ከእስልምና በፊትም ቅዱስ ስፍራ", 30, color=C_KAABA, weight=BOLD).move_to([-0.3, 4.95, 0])
        fit(head, 6.2)
        kl = label2("ካዕባ", "the Kaaba · Mecca", C_KAABA, 32, 20).move_to([-0.3, 0.05, 0])
        self.play(FadeIn(k, scale=0.8), FadeIn(kl), run_time=c.t(0.1))
        c.until(self.at(c, "ከእስልምና"))
        tents = VGroup(*[tent(0.5).move_to([x, -1.05, 0]) for x in np.linspace(-3.0, 2.4, 6)])
        self.play(FadeIn(head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(d, scale=0.5) for d in idols], lag_ratio=0.05),
                  LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tents], lag_ratio=0.08), run_time=c.t(0.16))
        n = ValueTracker(len(idols))
        cnt = self.live("ጣዖታት · idols:", lambda: n.get_value(), C_IDOL, 26).move_to([-0.3, -1.9, 0])
        self.add(cnt)
        c.until(self.at(c, "እስልምና ጣዖታቱን"))
        self.sfx("pop", -8)
        self.play(*[d.animate.set_color(C_BAD) for d in idols], run_time=0.2)
        self.topple(idols, n, min(1.4, max(0.4, self.at(c, "ካዕባውን ግን") - c.elapsed - 0.1)))
        c.until(self.at(c, "ካዕባውን ግን"))
        halo = Circle(radius=1.45, fill_color=C_KAABA, fill_opacity=0.18, stroke_color=C_KAABA, stroke_width=4).move_to(k)
        kept = self.badge("ካዕባው ቀረ · KEPT", color=C_KAABA, size=26).move_to([-0.3, 0.95, 0]).set_z_index(12)
        self.sfx("ding", -8)
        self.add(halo, k)
        self.play(FadeIn(halo, scale=0.6), Flash(k, color=C_KAABA, flash_radius=1.6, num_lines=16), FadeIn(kept, scale=1.5),
                  run_time=min(0.6, c.left(0.5)))
        self.wait(max(0, c.left(0.95)))
        cnt.num.clear_updaters()

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = am("inherit (ወረሰ) = ተቀብሎ ማስቀጠል", 32, color=C_KAABA, weight=BOLD)
        l2 = VGroup(idol(0.9), x_mark(r=0.18), am("ጣዖታት ተወገዱ", 30, color=C_IDOL), kaaba(0.55), check_mark(r=0.18),
                    am("ካዕባ ቀጠለ", 30, color=C_KAABA)).arrange(RIGHT, buff=0.22)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "ወረሰ"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=min(0.5, c.t(0.08)))
        c.until(self.at(c, "እስልምና ጣዖታቱን"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=min(0.5, c.t(0.08)))
        self.play(Circumscribe(content[2], color=C_KAABA), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": False, "C": True, "D": False}
WHY = {"A": "ተዋሐዱ · united", "B": "የጎሳ ጦርነት · raids", "D": "Hijri → አዲስ (622)"}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("inherit",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "እስልምና፣"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "የወረሰው"))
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
        with self.cue("kaaba") as c:
            self.clear(c.t(0.05))
            self.beat_kaaba(c)
        with self.cue("conquest") as c:
            self.clear(c.t(0.05))
            self.beat_conquest(c)
        with self.cue("qibla") as c:
            self.clear(c.t(0.05))
            self.beat_qibla(c)
        with self.cue("calendar") as c:
            self.clear(c.t(0.05))
            self.beat_calendar(c)
        with self.cue("state") as c:
            self.beat_state(c)
        with self.cue("raids") as c:
            self.beat_raids(c)
        with self.cue("answer") as c:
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
            self.beat_recap(c, ["Kaaba እና ሐጅ → ቀጠሉ (inherited)",
                                "ጣዖታት (idols) → ተወገዱ",
                                "Hijri calendar → አዲስ (622)"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "የዛግዌ ሥርወ መንግሥት ድክመት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("inherit",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "የወረሰው"))
            self.play(Circumscribe(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC), run_time=c.t(0.1))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_kaaba") as c:
            self.clear(c.t(0.04))
            self.beat_tt_kaaba(c)
        with self.cue("tt_cal") as c:
            self.clear(c.t(0.04))
            self.beat_calendar(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY, cover=0.55)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
