"""Daily promo 22 — why the kiremt rain comes in July and August: the overhead sun moves north of the equator
(about 20 N in July) and the rain belt (ITCZ) follows it over Ethiopia (about 3 N to 15 N), fed by moist winds.
Render (portrait only): ASPECT=9:16 manim -r 1080,1920 --fps 30 --media_dir media scenes.py TikTok
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("promo9_scenes", HERE.parent / "promo_009_addis_cool" / "scenes.py")
P9 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P9)

CX = L["cx"]


def at(x, y):
    return RIGHT * (CX + x) + UP * y

C_RAIN = "#38BDF8"
C_CLOUD = "#94A3B8"
C_SUN = "#FACC15"
C_WARM = "#F97316"
C_LAND = "#16A34A"
C_SEA = "#1E3A5F"

# simplified Ethiopia border (lon, lat), clockwise from the north-west (same outline as the geography episodes)
ETH = [(36.5, 14.3), (37.4, 14.5), (38.4, 14.4), (39.1, 14.7), (40.0, 14.5), (40.8, 13.9), (41.6, 13.3),
       (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (42.9, 10.9), (43.6, 9.4), (44.5, 8.9), (46.0, 8.0),
       (47.9, 8.0), (45.0, 5.0), (44.0, 4.9), (42.8, 4.3), (42.0, 4.0), (41.0, 3.9), (40.0, 3.9), (39.5, 3.5),
       (38.7, 3.6), (38.0, 3.6), (37.0, 4.4), (36.0, 4.5), (35.3, 5.4), (35.0, 6.0), (34.6, 6.5), (34.0, 7.2),
       (33.0, 7.8), (33.3, 8.4), (34.1, 8.6), (34.1, 9.5), (34.4, 10.6), (35.0, 11.0), (35.3, 12.0),
       (36.1, 12.7)]


def ethiopia(width, center):
    poly = Polygon(*[np.array([lon, lat, 0]) for lon, lat in ETH], fill_color=C_LAND, fill_opacity=0.55,
                   stroke_color=C_LAND, stroke_width=4)
    return poly.scale_to_fit_width(width).move_to(center)


def cloud(w=1.3):
    puffs = VGroup(Circle(radius=0.32), Circle(radius=0.42).shift(RIGHT * 0.42 + UP * 0.12), Circle(radius=0.3).shift(RIGHT * 0.86))
    puffs.set_fill(C_CLOUD, 1).set_stroke(width=0)
    base = RoundedRectangle(corner_radius=0.2, width=1.3, height=0.4, fill_color=C_CLOUD, fill_opacity=1, stroke_width=0)
    base.move_to(puffs).align_to(puffs, DOWN)
    return VGroup(puffs, base).scale_to_fit_width(w)


def chip(text, col, size=30, fg=BG):
    t = am(text, size, color=fg, weight=BOLD)
    return VGroup(RoundedRectangle(corner_radius=0.18, width=t.width + 0.45, height=t.height + 0.3, fill_color=col, fill_opacity=1,
                                   stroke_width=0), t)


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "GEOGRAPHY"

    def rain(self, x0, x1, y_top, n, seed, length=1.5):
        rng = np.random.default_rng(seed)
        return VGroup(*[Line(UP * 0.14, DOWN * 0.14, color=C_RAIN, stroke_width=5)
                        .move_to(RIGHT * rng.uniform(x0, x1) + UP * (y_top - rng.uniform(0, 0.5))) for _ in range(n)])

    def fall(self, drops, dist, rt):
        self.play(*[d.animate.shift(DOWN * dist).set_opacity(0) for d in drops], run_time=rt, rate_func=linear)
        self.remove(drops)

    def beat_hook(self, c):
        eth = ethiopia(3.0, at(0, 3.0))
        clouds = VGroup(cloud(1.5).move_to(at(-1.4, 4.85)), cloud(1.8).move_to(at(0.1, 5.0)), cloud(1.4).move_to(at(1.5, 4.8)))
        self.play(DrawBorderThenFill(eth), run_time=c.t(0.1))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[FadeIn(cl, shift=RIGHT * 0.5) for cl in clouds], lag_ratio=0.2), run_time=c.t(0.12))
        months = VGroup(chip("ሐምሌ", C_RAIN), chip("ነሐሴ", C_RAIN)).arrange(RIGHT, buff=0.5).move_to(at(0, 1.25))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in months], lag_ratio=0.3), run_time=c.t(0.08))
        x0, x1 = CX - 2.0, CX + 2.0
        for k in range(3):
            self.sfx("tick", -20)
            self.fall(self.rain(x0, x1, 4.45, 26, 5 + k), 1.9, c.t(0.11))
        card = RoundedRectangle(corner_radius=0.2, width=5.2, height=1.6, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_RAIN, stroke_width=4).move_to(at(0, -0.3))
        head = lat(self.HEAD, 26, color=C_RAIN, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.14)
        word = am("ክረምት", 48, color=INK, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        c.until(c.dur * 0.62)
        self.sfx("boing", -12)
        self.play(FadeIn(card, shift=UP * 0.4), FadeIn(head), Write(word), run_time=c.t(0.12))
        last = self.rain(x0, x1, 4.45, 26, 11)
        self.fall(last, 1.9, c.left(0.6))
        self.play(Indicate(word, color=C_RAIN, scale_factor=1.12), run_time=c.left(0.9))
        self.card = VGroup(eth, clouds, months, card, head, word)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.06))
        letters = "JFMAMJJASOND"
        blocks = VGroup()
        for i, ch in enumerate(letters):
            fill = C_RAIN if i in (6, 7) else (C_RAIN if i in (5, 8) else C_PANEL)
            op = 1 if i in (6, 7) else (0.3 if i in (5, 8) else 1)
            r = RoundedRectangle(corner_radius=0.08, width=0.46, height=0.8, fill_color=fill, fill_opacity=op,
                                 stroke_color=DIM, stroke_width=2)
            blocks.add(VGroup(r, lat(ch, 24, color=BG if i in (6, 7) else INK, weight=BOLD).move_to(r)))
        blocks.arrange(RIGHT, buff=0.06).move_to(at(0, 4.4))
        fit(blocks, 6.4)
        for b in blocks:   # start neutral, then the two rainy months light up
            b.save_state()
            b[0].set_fill(C_PANEL, 1)
            b[1].set_color(INK)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in blocks], lag_ratio=0.05), run_time=c.t(0.22))
        lab = am("ሐምሌ · ነሐሴ", 32, color=C_RAIN, weight=BOLD).next_to(VGroup(blocks[6], blocks[7]), DOWN, buff=0.25)
        self.sfx("pop", -12)
        self.play(*[Restore(b) for b in blocks], FadeIn(lab, shift=UP * 0.15), run_time=c.t(0.14))
        q = am("ለምን?", 60, color=C_ACC, weight=BOLD).move_to(at(0, 2.05))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(blocks, lab), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.05))
        slip = am("winter ስለሆነ? አይደለም!", 40, color=C_BAD, weight=BOLD).move_to(at(-0.45, 2.3))
        fit(slip, 5.0)
        self.play(FadeIn(slip, shift=UP * 0.2), run_time=c.t(0.1))
        c.until(c.onset(1, 0.38) - 0.1)
        cross = x_mark(r=0.36).next_to(slip, RIGHT, buff=0.2)
        self.sfx("wrong", -10)
        self.play(Create(cross), Indicate(slip, color=C_BAD), run_time=c.t(0.08))
        # the globe in July: the northern half is in summer, and Ethiopia is in the northern half
        R, ctr = 1.3, at(0, 0.0)
        north = Sector(radius=R, angle=PI, start_angle=0, fill_color=C_WARM, fill_opacity=0.75, stroke_width=0).move_arc_center_to(ctr)
        south = Sector(radius=R, angle=PI, start_angle=PI, fill_color=C_SEA, fill_opacity=0.9, stroke_width=0).move_arc_center_to(ctr)
        rim = Circle(radius=R, stroke_color=INK, stroke_width=4).move_to(ctr)
        eq = DashedLine(ctr + LEFT * R, ctr + RIGHT * R, color=INK, stroke_width=2)
        nl = lat("summer", 26, color=BG, weight=BOLD).move_to(ctr + UP * 0.62)
        sl = lat("winter", 26, color=INK, weight=BOLD).move_to(ctr + DOWN * 0.65)
        nn = am("ሰሜን", 26, color=C_WARM, weight=BOLD).next_to(ctr + LEFT * R + UP * 0.6, LEFT, buff=0.15)
        ss = am("ደቡብ", 26, color=INK, weight=BOLD).next_to(ctr + LEFT * R + DOWN * 0.6, LEFT, buff=0.15)
        dot = Dot(ctr + R * np.array([np.cos(9 * DEGREES) * 0.86, np.sin(9 * DEGREES), 0]), radius=0.09, color=C_LAND)
        when = am("ሰኔ – ነሐሴ", 28, color=C_WARM, weight=BOLD).next_to(ctr + RIGHT * R + UP * 0.6, RIGHT, buff=0.2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(south), FadeIn(north), Create(rim), Create(eq), run_time=c.t(0.12))
        self.play(FadeIn(nl), FadeIn(sl), FadeIn(nn), FadeIn(ss), FadeIn(when, shift=LEFT * 0.2), run_time=c.t(0.1))
        el = am("ኢትዮጵያ", 22, color=BG, weight=BOLD).next_to(dot, LEFT, buff=0.12)
        self.sfx("pop", -12)
        self.play(FadeIn(dot, scale=0.3), FadeIn(el), run_time=c.t(0.1))
        self.play(Indicate(nn, color=C_ACC, scale_factor=1.15), Indicate(when, color=C_ACC, scale_factor=1.1), run_time=c.left(0.7))
        self.wrong_g = VGroup(slip, cross, north, south, rim, eq, nl, sl, nn, ss, dot, el, when)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        R, ctr = 1.95, at(-1.1, 2.35)

        def surf(deg, r=R):
            a = deg * DEGREES
            return ctr + r * np.array([np.cos(a), np.sin(a), 0])

        globe = Circle(radius=R, stroke_color=INK, stroke_width=4, fill_color=C_SEA, fill_opacity=0.6).move_to(ctr)
        eq = DashedLine(surf(180), surf(0), color=DIM, stroke_width=2)
        tc = 23.4
        trop = DashedLine(surf(180 - tc), surf(tc), color=DIM, stroke_width=2)
        eql = am("ኢኳተር", 22, color=INK, weight=BOLD).next_to(surf(180) + RIGHT * 0.95, UP, buff=0.06)
        trl = lat("Tropic of Cancer", 20, color=INK, weight=BOLD).next_to(surf(180 - tc) + RIGHT * 1.2, UP, buff=0.06)
        eth = Arc(radius=R, start_angle=3 * DEGREES, angle=12 * DEGREES, arc_center=ctr, color=C_LAND, stroke_width=12)
        edot = Dot(surf(9), radius=0.1, color=C_LAND)
        etl = am("ኢትዮጵያ", 22, color=C_LAND, weight=BOLD).next_to(surf(9, R - 0.15), LEFT, buff=0.42)
        title = chip("ITCZ · የዝናብ ቀበቶ", C_CLOUD, 28).move_to(at(0, 5.08))
        self.play(FadeIn(globe), Create(eq), Create(trop), FadeIn(eql), FadeIn(trl), FadeIn(title, shift=DOWN * 0.2), run_time=c.t(0.08))
        self.play(Create(eth), FadeIn(edot, scale=0.3), FadeIn(etl), run_time=c.t(0.06))

        phi = ValueTracker(0.0)

        def rays():
            p = phi.get_value()
            d = np.array([np.cos(p * DEGREES), np.sin(p * DEGREES), 0])
            n = np.array([-d[1], d[0], 0])
            g = VGroup()
            for s in (-0.7, 0.0, 0.7):
                hit = np.sqrt(R ** 2 - s ** 2)
                g.add(Arrow(ctr + n * s + d * (R + 1.55), ctr + n * s + d * (hit + 0.04), buff=0, color=C_SUN,
                            stroke_width=7 if s == 0 else 4, max_tip_length_to_length_ratio=0.12))
            g.add(Circle(radius=0.26, fill_color=C_SUN, fill_opacity=1, stroke_width=0).move_to(ctr + d * (R + 1.75)))
            return g

        def belt():
            psi = 0.6 * phi.get_value()
            puffs = VGroup(*[Circle(radius=r, fill_color=C_CLOUD, fill_opacity=0.95, stroke_width=0).move_to(surf(psi + o, R + 0.32))
                             for o, r in ((-6, 0.24), (-2, 0.3), (2.5, 0.3), (6.5, 0.24))])
            return puffs

        rr = always_redraw(rays)
        bb = always_redraw(belt)
        read = always_redraw(lambda: VGroup(am("ቀጥ ያለ ፀሐይ:", 26, color=C_SUN, weight=BOLD),
                                            lat(f"{phi.get_value():.0f}°N", 28, color=C_SUN, weight=BOLD)).arrange(RIGHT, buff=0.15)
                             .move_to(at(-0.4, 4.58)))
        self.sfx("whoosh", -12)
        self.play(FadeIn(rr), FadeIn(read), run_time=c.t(0.05))
        self.play(FadeIn(bb), run_time=c.t(0.04))
        self.play(phi.animate.set_value(20.0), run_time=c.t(0.25), rate_func=smooth)
        mon = am("ሐምሌ", 26, color=C_SUN, weight=BOLD).next_to(read, RIGHT, buff=0.25)
        self.play(FadeIn(mon, scale=0.6), run_time=c.t(0.04))
        # moist winds flow into the belt, rain falls on the highlands
        psi = 12.0
        winds = VGroup(*[ArcBetweenPoints(surf(-24, R + rad), surf(psi - 9, R + rad), angle=0.35, color=C_RAIN, stroke_width=5)
                         .add_tip(tip_length=0.18) for rad in (0.35, 0.75)])
        wl = am("እርጥብ ነፋስ", 24, color=C_RAIN, weight=BOLD).next_to(surf(-30, R + 0.55), DOWN, buff=0.2)
        self.play(*[Create(w) for w in winds], FadeIn(wl), run_time=c.t(0.07))
        lbl = lat("ITCZ", 18, color=BG, weight=BOLD).move_to(surf(psi, R + 0.34))
        drops = VGroup(*[Line(surf(a, R + 0.12), surf(a, R - 0.12), color=C_RAIN, stroke_width=5) for a in (6, 9.5, 13, 16.5)])
        self.sfx("tick", -14)
        self.play(FadeIn(lbl), LaggedStart(*[Create(d) for d in drops], lag_ratio=0.2), run_time=c.t(0.07))
        self.play(*[d.animate.shift((surf(9, R - 0.2) - surf(9, R)) * 0.6) for d in drops], Indicate(eth, color=C_RAIN),
                  run_time=c.t(0.05))
        for m in (rr, bb, read):
            m.clear_updaters()
        lbl.set_z_index(5)
        self.finish_see(c, "ፀሐይ ወደ ሰሜን → ዝናብ ወደ ኢትዮጵያ", at(0, -0.45))
