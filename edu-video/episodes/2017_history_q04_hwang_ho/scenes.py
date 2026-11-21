"""2017 E.C. History · Question 4 — where is the origin of ancient Chinese civilization? Hwang Ho Valley (A).

No key is published for this paper; answer determined independently (see question.md, "Answer check": "Hwang Ho"
literally means "Yellow River", so B names the same river; the question asks for the PLACE of origin, the valley,
and A is the full textbook term).
What the animation shows:
    * hook: a map of China; two neutral labels, "Hwang Ho Valley" and "Yellow River", point at the SAME river — "?"
    * the trap: "Yellow River" is the famous name → B. But what does "Hwang Ho" mean?
    * NAME: 黄 huáng = yellow, 河 hé = river → 黄河 → Huáng Hé → Hwang Ho → Yellow River
    * SILT: the river draws from its source (clear blue) with a live length readout; wind blows loess dust from the
      Gobi onto the Loess Plateau; where the river cuts through the plateau it turns yellow (5,464 km), silt flows
    * VALLEY: a cross-section — floods rise and lay yellow silt layers on the banks; the valley glows green on the map
    * FARM: millet grows, Neolithic villages (Yangshao ≈5000 BCE); later Shang (≈1600–1046 BCE): bronze ding and
      oracle bones, Zhengzhou/Anyang pins
    * RIVER vs VALLEY: A and B name the same river (=); B is not a wrong place, but the question asks the place of
      origin: a line (river) vs an area (valley); the textbook term is "Hwang Ho Valley"
    * WORLD: river-valley civilizations (Nile, Tigris–Euphrates, Indus, Hwang Ho); the Euphrates is Mesopotamia,
      ≈6,280 km from the Hwang Ho (live readout)
    * YANGTZE: southern China; the Hwang Ho glow spreads south later (≈1600 → 500 BCE readout)
Colours: Yellow River / Hwang Ho yellow, loess ochre, fertile valley green, Yangtze blue, Euphrates orange,
Nile violet, Indus teal.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (BABYLON, C_BRONZE, C_EU, C_FARM, C_HH, C_INDUS, C_LOESS, C_NILE, C_WATER, C_YZ,  # noqa: E402
                        EU_KM, LOESS, SITES, VALLEY, W_CIVS, YR_KM, ZHENGZHOU, char_card, china_map, ding, han,
                        hut, millet, oracle_bone, world_map)

Q = json.loads((HERE / "script.json").read_text())["question"]

if PORTRAIT:
    H = dict(title_y=4.85, w=6.0, c=np.array([-0.3, 1.0, 0]), l1=np.array([-0.9, 3.75, 0]),
             l2=np.array([0.4, -1.75, 0]))
    P = dict(cn_w=6.0, cn_c=np.array([-0.3, -0.1, 0]), wd_w=6.4, wd_c=np.array([-0.3, 3.55, 0]))
else:
    H = dict(title_y=3.35, w=6.0, c=np.array([0.0, -0.25, 0]), l1=np.array([-5.0, 1.3, 0]),
             l2=np.array([5.0, -0.9, 0]))
    P = dict(cn_w=6.4, cn_c=np.array([-3.15, 0.3, 0]), panel=np.array([3.65, 0.3, 0]),
             wd_w=12.4, wd_c=np.array([0.0, 0.15, 0]))


def neutral_label(text, size=30):
    t = lat(text, size, color=INK, weight=BOLD)
    t.src = text
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.45, height=t.height + 0.3, fill_color=C_CARD,
                           fill_opacity=1, stroke_color=DIM, stroke_width=2.5)
    return VGroup(box, t.move_to(box))


def book(s=1.0, color=C_ACC):
    cover = RoundedRectangle(corner_radius=0.06, width=0.9, height=1.1, fill_color=color, fill_opacity=0.3,
                             stroke_color=color, stroke_width=3)
    spine = Line(cover.get_corner(UL) + RIGHT * 0.13, cover.get_corner(DL) + RIGHT * 0.13, color=color, stroke_width=3)
    lines = VGroup(*[Line(LEFT * 0.22, RIGHT * 0.22).shift(UP * (0.25 - 0.17 * i) + RIGHT * 0.07)
                     for i in range(4)]).set_stroke(color, 2.5)
    return VGroup(cover, spine, lines).scale(s)


def wave_icon(s=1.0, color=C_WATER):
    return VGroup(*[FunctionGraph(lambda x: 0.08 * np.sin(6 * x), x_range=[-0.5, 0.5], color=color,
                                  stroke_width=5).shift(UP * (0.18 - 0.18 * i)) for i in range(3)]).scale(s)


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def pin(self, m, key, text, color, side=RIGHT, size=20):
        d = Dot(m.ll(*SITES[key]), radius=0.07, color=color, stroke_color=BG, stroke_width=2).set_z_index(6)
        t = lat(text, size, color=color, weight=BOLD)
        plate = BackgroundRectangle(t, color=BG, fill_opacity=0.75, buff=0.04)
        lbl = VGroup(plate, t).next_to(d, side, buff=0.08).set_z_index(6)
        return VGroup(d, lbl)

    def flow(self, path, n=8, color=C_HH, r=0.045):
        dots = VGroup(*[Dot(radius=r, color=color).set_z_index(5) for _ in range(n)])
        p0 = [i / n for i in range(n)]

        def upd(mob, a):
            for d, p in zip(mob, p0):
                d.move_to(path.point_from_proportion((p + 0.6 * a) % 1.0))
        upd(dots, 0)
        return dots, upd

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        title = am("ወንዝ ወይስ ሸለቆ?", L["title"] - 10, weight=BOLD).move_to([L["cx"], H["title_y"], 0])
        fit(title)
        m = m2 = china_map(H["w"], H["c"])
        up, down, yz = m.yr_up, m.yr_down, m.yz.set_stroke(opacity=0.5)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(m), run_time=min(0.8, c.t(0.1)))
        self.play(Create(up), Create(yz), run_time=c.t(0.1))
        self.play(Create(down), run_time=c.t(0.1))
        l1 = neutral_label("Hwang Ho Valley", 28).move_to(H["l1"])
        l2 = neutral_label("Yellow River", 28).move_to(H["l2"])
        p1, p2 = m2.ll(110.4, 36.4), m2.ll(114.3, 34.95)
        a1 = Arrow(l1.get_bottom() if PORTRAIT else l1.get_right(), p1, buff=0.1, color=INK, stroke_width=5,
                   max_tip_length_to_length_ratio=0.15)
        a2 = Arrow(l2.get_top() if PORTRAIT else l2.get_left(), p2, buff=0.1, color=INK, stroke_width=5,
                   max_tip_length_to_length_ratio=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(l1, shift=RIGHT * 0.3), GrowArrow(a1), run_time=c.t(0.08))
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(l2, shift=LEFT * 0.3), GrowArrow(a2), run_time=c.t(0.08))
        q = lat("?", 70, color=C_ACC, weight=BOLD).move_to(m2.ll(116.0, 39.6)).set_z_index(8)
        self.sfx("pop", -6)
        self.play(FadeIn(q, scale=0.4), Indicate(down, color=WHITE, scale_factor=1.0), run_time=min(0.7, c.left(0.4)))
        self.play(Wiggle(q), Wiggle(l1, scale_value=1.05), Wiggle(l2, scale_value=1.05), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, m, up, down, yz, l1, l2, a1, a2, q)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ ሁዋንግ", "ቢ ቢጫው", "ሲ ኤፍራጥስ", "ዲ ያንግትዜ")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        B = self.opts[1]
        self.play(B[0].animate.set_stroke(C_HH, width=5), B[2].animate.set_color(C_HH), run_time=c.t(0.08))
        chip1 = self.row_chip(1, [am("ታዋቂ ስም · famous name", 24, color=C_HH, weight=BOLD)], color=C_HH)
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(0, [lat("Hwang Ho = ?", 26, color=C_ACC, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip2, shift=LEFT * 0.2), Indicate(self.opts[0][2], color=C_ACC, scale_factor=1.08),
                  run_time=c.t(0.12))
        self.play(Wiggle(chip2), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        B = self.opts[1]
        B[0].set_stroke(DIM, width=2.5)
        B[2].set_color(INK)

    # ------------------------------------------------------------------ the name: 黄河 = Yellow River
    def beat_name(self, c):
        if PORTRAIT:
            xs, yc, yp, ym, chain_y, s = (-1.95, 1.35), 3.6, 2.2, 1.35, -0.7, 1.5
        else:
            xs, yc, yp, ym, chain_y, s = (-2.4, 2.4), 2.0, 0.75, 0.0, -1.85, 1.25
        cards = [char_card(ch, s).move_to([x, yc, 0]) for ch, x in zip("黄河", xs)]
        pins = [lat(p, 34, color=DIM, weight=BOLD).move_to([x, yp, 0]) for p, x in zip(("huáng", "hé"), xs)]
        sw = RoundedRectangle(corner_radius=0.08, width=0.5, height=0.36, fill_color=C_HH, fill_opacity=1, stroke_width=0)
        means = [VGroup(sw, am("ቢጫ · yellow", 30, color=C_HH, weight=BOLD)).arrange(RIGHT, buff=0.2),
                 VGroup(wave_icon(0.7), am("ወንዝ · river", 30, color=C_WATER, weight=BOLD)).arrange(RIGHT, buff=0.2)]
        for mn, x in zip(means, xs):
            if PORTRAIT:
                mn.scale_to_fit_width(min(mn.width, 2.9))
            mn.move_to([x, ym, 0])
        self.sfx("whoosh", -12)
        self.play(*[FadeIn(cd, scale=0.8) for cd in cards], *[FadeIn(p, shift=UP * 0.1) for p in pins], run_time=c.t(0.1))
        c.until(self.at(c, "ቢጫ"))
        self.sfx("pop", -10)
        self.play(FadeIn(means[0], shift=UP * 0.2), Indicate(cards[0], color=C_HH, scale_factor=1.1), run_time=c.t(0.1))
        c.until(self.at(c, "ወንዝ"))
        self.sfx("pop", -10)
        self.play(FadeIn(means[1], shift=UP * 0.2), Indicate(cards[1], color=C_WATER, scale_factor=1.1), run_time=c.t(0.1))
        c.until(self.at(c, "ስለዚህ"))
        k = 1.3 if PORTRAIT else 1.0
        items = [han("黄河", 40 * k, C_HH), lat("Huáng Hé", 32 * k, color=INK, weight=BOLD),
                 lat("Hwang Ho", 32 * k, color=C_HH, weight=BOLD), lat("Yellow River", 32 * k, color=C_HH, weight=BOLD)]
        arrows = [Arrow(LEFT * 0.3, RIGHT * 0.3, color=DIM, stroke_width=5, buff=0) for _ in range(3)]
        if PORTRAIT:
            r1 = VGroup(items[0], arrows[0], items[1]).arrange(RIGHT, buff=0.18)
            eq = lat("=", 56, color=C_ACC, weight=BOLD)
            r2 = VGroup(items[2], eq, items[3]).arrange(RIGHT, buff=0.3)
            chain = VGroup(r1, r2).arrange(DOWN, buff=0.55)
            parts = [r1, r2]
        else:
            eq = lat("=", 48, color=C_ACC, weight=BOLD)
            chain = VGroup(items[0], arrows[0], items[1], arrows[1], items[2], eq, items[3]).arrange(RIGHT, buff=0.25)
            parts = [VGroup(items[0], arrows[0], items[1], arrows[1]), VGroup(items[2], eq, items[3])]
        fit(chain, L["max_w"] - 0.4)
        chain.move_to([L["cx"], chain_y, 0])
        box = SurroundingRectangle(parts[1], color=C_ACC, buff=0.15, corner_radius=0.12)
        self.play(FadeIn(parts[0], shift=RIGHT * 0.3), run_time=c.t(0.12))
        self.sfx("ding", -8)
        self.play(FadeIn(parts[1], shift=RIGHT * 0.3), Create(box), run_time=c.t(0.1))
        self.play(Flash(eq, color=C_ACC, line_length=0.3, num_lines=12), Indicate(eq, color=C_ACC, scale_factor=1.6),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ silt: loess turns the river yellow
    def beat_silt(self, c):
        m = china_map(P["cn_w"], P["cn_c"])
        self.cn = m
        loess = m.region(LOESS, C_LOESS, 0.45, 0).set_z_index(1)
        up, down = m.yr_up.set_z_index(3), m.yr_down.set_z_index(3)
        km = ValueTracker(0)
        head = lat("Yellow River", 32, color=C_HH, weight=BOLD)
        ro = self.readout("", km, "km", decimals=0, color=C_HH, size=44)
        panel = VGroup(head, ro).arrange(DOWN, buff=0.25).move_to(P["panel"] + UP * 2.0)
        self.play(FadeIn(m), FadeIn(head), FadeIn(ro), run_time=c.t(0.08))
        src = lat("source", 18, color=C_WATER).next_to(m.ll(95.9, 34.9), DOWN, buff=0.08)
        self.play(Create(up, rate_func=linear), km.animate(rate_func=linear).set_value(2400), FadeIn(src),
                  run_time=c.t(0.16))
        c.until(self.at(c, "ሎዝ"))
        gobi = am("ጎቢ · Gobi", 22, color=DIM).move_to(m.ll(*SITES["gobi"]))
        winds = VGroup(*[Arrow(m.ll(lo, la), m.ll(lo + 3.0, la - 2.6), buff=0, color="#E7D7B0", stroke_width=4,
                               max_tip_length_to_length_ratio=0.25) for lo, la in ((100.0, 41.0), (103.5, 41.6), (107.0, 42.2))])
        rng = np.random.default_rng(4)
        dust = VGroup(*[Dot(m.ll(rng.uniform(99, 108), rng.uniform(40.5, 42.5)), radius=0.035, color=C_LOESS)
                        for _ in range(26)])
        targets = [m.ll(rng.uniform(103, 112), rng.uniform(35.2, 38.6)) for _ in dust]
        lname = VGroup(am("ሎዝ · loess", 24, color=C_LOESS, weight=BOLD),
                       am("ቢጫ ለም አፈር", 20, color=C_LOESS)).arrange(DOWN, buff=0.04)
        lplate = BackgroundRectangle(lname, color=BG, fill_opacity=0.7, buff=0.06)
        ltag = VGroup(lplate, lname).move_to(m.ll(100.0, 38.6)).set_z_index(6)
        self.play(FadeIn(gobi), LaggedStart(*[GrowArrow(w) for w in winds], lag_ratio=0.2), FadeIn(dust), run_time=c.t(0.1))
        self.play(*[d.animate.move_to(t) for d, t in zip(dust, targets)], FadeIn(loess), run_time=c.t(0.14))
        self.play(FadeIn(ltag, shift=UP * 0.1), FadeOut(dust), run_time=c.t(0.06))
        c.until(self.at(c, "ከደጋው"))
        self.sfx("whoosh", -12)
        self.play(Create(down, rate_func=linear), km.animate(rate_func=linear).set_value(YR_KM), run_time=c.t(0.18))
        dots, upd = self.flow(down, 10)
        self.add(dots)
        self.play(UpdateFromAlphaFunc(dots, upd), Indicate(head, color=C_HH, scale_factor=1.15),
                  run_time=max(1 / 30, c.left(0.85)))
        self.silt = VGroup(loess, ltag, gobi, winds, src, dots)
        self.km_panel = panel

    # ------------------------------------------------------------------ valley: floods lay silt on the banks
    def beat_valley(self, c):
        m = self.cn
        self.drop(self.km_panel, self.silt[2], self.silt[3], self.silt[4], self.silt[5], rt=c.t(0.04))
        cx, cy = (P["panel"] + DOWN * 0.1)[:2]
        # cross-section of the valley: a wide flat floor, the channel in the middle
        prof = [(-2.6, 1.1), (-2.0, 0.25), (-0.55, 0.0), (-0.35, -0.45), (0.35, -0.45), (0.55, 0.0), (2.0, 0.25), (2.6, 1.1)]
        ground = Polygon(*[[cx + x, cy + y, 0] for x, y in prof], [cx + 2.6, cy - 1.0, 0], [cx - 2.6, cy - 1.0, 0],
                         fill_color="#5B4630", fill_opacity=1, stroke_color="#A38A5C", stroke_width=3)
        water = Rectangle(width=0.7, height=0.3, fill_color=C_HH, fill_opacity=0.9, stroke_width=0)
        water.move_to([cx, cy - 0.3, 0])
        cap = am("የሸለቆው ቁርጥ ገጽታ · cross-section", 22, color=DIM).move_to([cx, cy + 1.75, 0])
        self.play(FadeIn(ground), FadeIn(water), FadeIn(cap), run_time=c.t(0.1))
        layers = VGroup()
        c.until(self.at(c, "በመካከለኛውና"))
        for i in range(3):
            flood = Rectangle(width=4.4, height=0.42, fill_color=C_HH, fill_opacity=0.55, stroke_width=0)
            flood.move_to([cx, cy + 0.1 + 0.06 * i, 0])
            lay = VGroup(*[Rectangle(width=1.45, height=0.07, fill_color=C_LOESS, fill_opacity=1, stroke_width=0)
                           .move_to([cx + sx * 1.3, cy + 0.035 + 0.07 * i, 0]) for sx in (-1, 1)])
            self.sfx("whoosh", -16)
            self.play(FadeIn(flood, shift=UP * 0.15), run_time=c.t(0.05))
            self.play(FadeOut(flood), FadeIn(lay), run_time=c.t(0.06))
            layers.add(lay)
        silt_l = am("ለም አፈር · fertile silt", 22, color=C_LOESS, weight=BOLD).next_to(ground, DOWN, buff=0.15)
        self.play(FadeIn(silt_l), run_time=c.t(0.05))
        c.until(self.at(c, "መሬቱም"))
        vreg = m.region(VALLEY, C_FARM, 0.35, 2).set_z_index(2)
        self.sfx("ding", -10)
        self.play(FadeIn(vreg, scale=0.9), layers.animate.set_color(C_FARM), silt_l.animate.set_color(C_FARM),
                  run_time=c.t(0.12))
        self.play(Indicate(vreg, color=C_FARM, scale_factor=1.05), run_time=max(1 / 30, c.left(0.7)))
        self.vreg = vreg
        self.xsec = VGroup(ground, water, cap, layers, silt_l)

    # ------------------------------------------------------------------ farmers, villages, Shang
    def beat_farm(self, c):
        m = self.cn
        self.drop(self.xsec, rt=c.t(0.04))
        cx, cy = P["panel"][:2]
        soil = Rectangle(width=5.0, height=0.35, fill_color="#5B4630", fill_opacity=1, stroke_width=0).move_to([cx, cy - 1.2, 0])
        stalks = VGroup(*[millet(0.85).move_to([cx - 2.1 + 0.45 * i, cy - 0.55, 0]) for i in range(6)])
        huts = VGroup(hut(1.0), hut(0.8)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
        huts.move_to([cx + 1.5, soil.get_top()[1], 0], aligned_edge=DOWN)
        cap = VGroup(lat("Yangshao", 28, color=C_FARM, weight=BOLD), am("መንደሮች · ≈5000 BCE", 22, color=C_FARM)
                     ).arrange(DOWN, buff=0.06).move_to([cx, cy + 1.6, 0])
        self.play(FadeIn(soil), run_time=c.t(0.04))
        c.until(self.at(c, "ሚሌት"))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[GrowFromEdge(s, DOWN) for s in stalks], lag_ratio=0.15), run_time=c.t(0.12))
        c.until(self.at(c, "መንደሮችም"))
        mh = VGroup(*[hut(0.18).move_to(m.ll(*SITES[k])).set_z_index(7) for k in ("banpo", "yangshao")])
        self.sfx("pop", -12)
        self.play(FadeIn(huts, shift=UP * 0.2), FadeIn(cap), LaggedStart(*[FadeIn(h, scale=0.4) for h in mh], lag_ratio=0.3),
                  run_time=c.t(0.12))
        c.until(self.at(c, "የሻንግ"))
        dg = ding(0.9)
        ob = oracle_bone(1.0)
        art = VGroup(dg, ob).arrange(RIGHT, buff=0.7).move_to([cx, cy - 0.3, 0])
        cap2 = VGroup(lat("Shang", 30, color=C_BRONZE, weight=BOLD), am("≈1600–1046 BCE", 22, color=C_BRONZE)
                      ).arrange(DOWN, buff=0.06).move_to(cap)
        labs = VGroup(am("ነሐስ · bronze", 20, color=C_BRONZE).next_to(dg, DOWN, buff=0.12),
                      am("oracle bone · ጽሑፍ", 20, color="#EADFC4").next_to(ob, DOWN, buff=0.12))
        self.play(FadeOut(VGroup(soil, stalks, huts)), ReplacementTransform(cap, cap2), run_time=c.t(0.06))
        self.sfx("ding", -10)
        pins = VGroup(self.pin(m, "zhengzhou", "Zhengzhou", C_BRONZE, DOWN, 16),
                      self.pin(m, "anyang", "Anyang", C_BRONZE, RIGHT, 16))
        self.play(FadeIn(dg, shift=UP * 0.2), FadeIn(ob, shift=UP * 0.2), FadeIn(labs),
                  LaggedStart(*[FadeIn(p, scale=0.5) for p in pins], lag_ratio=0.3), run_time=c.t(0.12))
        self.play(Indicate(ob[2], color=C_ACC, scale_factor=1.3), Wiggle(dg, scale_value=1.05),
                  run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ river (B) vs valley (A)
    def build_rv(self):
        if PORTRAIT:
            la, lb = neutral_label("A  Hwang Ho Valley", 32), neutral_label("B  Yellow River", 32)
            la.move_to([L["cx"], 4.6, 0])
            lb.move_to([L["cx"], 3.6, 0])
            W, yc = 5.6, 1.35
        else:
            la, lb = neutral_label("A  Hwang Ho Valley", 30), neutral_label("B  Yellow River", 30)
            la.move_to([-3.4, 2.85, 0])
            lb.move_to([3.4, 2.85, 0])
            W, yc = 11.6, 0.55
        band = Rectangle(width=W, height=2.3 if PORTRAIT else 1.9, fill_color=C_FARM, fill_opacity=0.16, stroke_width=0).move_to([L["cx"], yc, 0])
        edges = VGroup(*[DashedLine(band.get_corner(a), band.get_corner(b), color=C_FARM, stroke_width=2,
                                    dash_length=0.12) for a, b in ((UL, UR), (DL, DR))])
        river = FunctionGraph(lambda x: 0.12 * np.sin(2.2 * x), x_range=[-W / 2, W / 2], color=C_HH,
                              stroke_width=10).move_to([L["cx"], yc, 0])
        rng = np.random.default_rng(3)
        deco = VGroup()
        for i in range(6 if PORTRAIT else 10):
            x = L["cx"] - W / 2 + 0.5 + i * (W - 1.0) / ((6 if PORTRAIT else 10) - 1)
            yy = yc + (0.55 if i % 2 == 0 else -0.6)
            deco.add((millet(0.42) if rng.random() < 0.6 else hut(0.38)).move_to([x, yy, 0]))
        return dict(la=la, lb=lb, band=band, edges=edges, river=river, deco=deco, yc=yc, W=W)

    def beat_same(self, c):
        R = self.build_rv()
        self.rv = R
        la, lb, river = R["la"], R["lb"], R["river"]
        self.play(FadeIn(la, shift=DOWN * 0.2), FadeIn(lb, shift=DOWN * 0.2), Create(river), run_time=c.t(0.12))
        c.until(self.at(c, "አንድ ወንዝን"))
        ua = find_word(la[1], "Hwang Ho")
        ub = find_word(lb[1], "Yellow River")
        ua = ua if ua is not None else la[1]
        ub = ub if ub is not None else lb[1]
        lines = VGroup(Underline(ua, color=C_HH, stroke_width=5), Underline(ub, color=C_HH, stroke_width=5))
        pa, pb = river.point_from_proportion(0.3), river.point_from_proportion(0.7)
        aa = Arrow(la.get_bottom(), pa, buff=0.1, color=INK, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        ab = Arrow(lb.get_bottom() + (RIGHT * 1.2 if PORTRAIT else ORIGIN), pb, buff=0.1, color=INK, stroke_width=4,
                   max_tip_length_to_length_ratio=0.12)
        eq = lat("=", 60, color=C_ACC, weight=BOLD)
        eq.move_to((la.get_right() + lb.get_left()) / 2 if not PORTRAIT else la.get_right() + RIGHT * 0.45 + DOWN * 0.4)
        self.play(Create(lines), GrowArrow(aa), GrowArrow(ab), run_time=c.t(0.12))
        self.sfx("pop", -8)
        self.play(FadeIn(eq, scale=0.4), Flash(eq, color=C_ACC, line_length=0.25), ua.animate.set_color(C_HH),
                  ub.animate.set_color(C_HH), run_time=c.t(0.08))
        c.until(self.at(c, "ቢ የተሳሳተ"))
        chip = am("ቦታው ትክክል · right river", 22, color=INK)
        chipb = VGroup(BackgroundRectangle(chip, color=C_CARD, fill_opacity=1, buff=0.1), chip).next_to(
            river.point_from_proportion(0.75), DOWN, buff=0.35)
        self.play(FadeIn(chipb, shift=UP * 0.15), run_time=c.t(0.08))
        c.until(self.at(c, "ግን ጥያቄው"))
        ques = VGroup(lat("origin", 34, color=C_ACC, weight=BOLD), lat("=", 34, color=DIM),
                      am("መነሻ ቦታ ?", 32, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.2)
        ques.move_to([L["cx"], R["yc"] - 1.75, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(ques, shift=UP * 0.2), run_time=c.t(0.08))
        self.play(Indicate(ques[0], color=C_ACC, scale_factor=1.25), run_time=max(1 / 30, c.left(0.6)))
        R.update(lines=lines, aa=aa, ab=ab, eq=eq, chip=chipb, ques=ques)

    def beat_place(self, c):
        if not hasattr(self, "rv"):      # TikTok: comes straight after the name, build the picture quickly
            R = self.build_rv()
            self.rv = R
            ua = find_word(R["la"][1], "Hwang Ho")
            ub = find_word(R["lb"][1], "Yellow River")
            for u in (ua, ub):
                if u is not None:
                    u.set_color(C_HH)
            self.play(FadeIn(R["la"]), FadeIn(R["lb"]), Create(R["river"]), run_time=c.t(0.08))
        R = self.rv
        if "ques" in R:
            self.drop(R["chip"], rt=0.2)
        band, edges, deco = R["band"], R["edges"], R["deco"]
        c.until(self.at(c, "በወንዙ ዳር"))
        self.play(FadeIn(band), Create(edges), run_time=c.t(0.08))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(d, scale=0.4, shift=UP * 0.1) for d in deco], lag_ratio=0.12), run_time=c.t(0.14))
        # a line (the river) vs an area (the valley)
        brace = Brace(band, LEFT if not PORTRAIT else RIGHT, color=C_FARM)
        blab = am("ሸለቆ · valley", 24, color=C_FARM, weight=BOLD)
        if PORTRAIT:
            blab.next_to(band, DOWN, buff=0.12).align_to(band, RIGHT)
        else:
            blab.next_to(band, DOWN, buff=0.12).align_to(band, LEFT)
        rlab = am("ወንዝ · river (line)", 22, color=C_HH)
        rlab = VGroup(BackgroundRectangle(rlab, color=BG, fill_opacity=0.8, buff=0.05), rlab).next_to(
            R["river"].point_from_proportion(0.8), DOWN, buff=0.3).set_z_index(6)
        uv = find_word(R["la"][1], "Valley")
        self.play(GrowFromCenter(brace), FadeIn(blab), FadeIn(rlab), *([uv.animate.set_color(C_FARM)] if uv is not None else []),
                  run_time=c.t(0.1))
        c.until(self.at(c, "መማሪያ"))
        bk = book(1.0 if PORTRAIT else 0.8, C_ACC)
        btxt = VGroup(am("መማሪያ መጽሐፍ", 26 if PORTRAIT else 22, color=DIM),
                      lat("“Hwang Ho Valley”", 34 if PORTRAIT else 28, color=C_ACC, weight=BOLD)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        bg = VGroup(bk, btxt).arrange(RIGHT, buff=0.3)
        if PORTRAIT:
            bg.move_to([L["cx"], -1.15, 0])
        else:
            bg.move_to([L["cx"], -2.15, 0])
        if "ques" in R:
            self.drop(R["ques"], rt=0.2)
        self.sfx("ding", -10)
        self.play(FadeIn(bg, shift=UP * 0.2), run_time=c.t(0.1))
        self.play(Indicate(btxt[1], color=C_ACC, scale_factor=1.12), Indicate(band, color=C_FARM, scale_factor=1.0),
                  run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ river-valley civilizations, Euphrates
    def build_world(self):
        m = world_map(P["wd_w"], P["wd_c"])
        self.wm, self.wr = m, m.rivers
        return m

    def civ(self, m, key, name, color, side, size=22):
        g = Circle(radius=m.k * 6, fill_color=color, fill_opacity=0.3, stroke_color=color, stroke_width=3)
        g.move_to(m.ll(*W_CIVS[key])).set_z_index(4)
        t = lat(name, size, color=color, weight=BOLD)
        lbl = VGroup(BackgroundRectangle(t, color=BG, fill_opacity=0.75, buff=0.05), t).next_to(g, side, buff=0.08)
        return VGroup(g, lbl.set_z_index(6))

    def beat_world(self, c):
        m = self.build_world()
        head = am("የወንዝ ሸለቆ ሥልጣኔዎች · river-valley civilizations", 30, color=INK, weight=BOLD)
        head.move_to([L["cx"], 3.45, 0])
        fit(head)
        self.play(FadeIn(m), FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.1))
        self.play(*[Create(r) for r in self.wr.values()], run_time=c.t(0.1))
        civs = {"nile": self.civ(m, "nile", "Nile · Egypt", C_NILE, DOWN),
                "meso": self.civ(m, "meso", "Tigris–Euphrates", C_EU, UP),
                "indus": self.civ(m, "indus", "Indus", C_INDUS, DOWN),
                "hh": self.civ(m, "hh", "Hwang Ho · China", C_HH, DOWN)}
        for k, mk in (("nile", "ዓባይ"), ("meso", "ጤግሮስ"), ("indus", "ኢንደስ"), ("hh", "እና ሁዋንግ ሆ")):
            c.until(self.at(c, mk))
            self.sfx("pop", -12)
            self.play(FadeIn(civs[k][0], scale=0.4), FadeIn(civs[k][1], shift=UP * 0.1), run_time=min(0.5, c.left(0.3)))
        self.wait(max(0, c.left(0.95)))
        self.civs, self.whead = civs, head

    def beat_euphrates(self, c):
        m = self.wm
        eu = self.wr["euphrates"]
        others = [self.civs[k] for k in ("nile", "indus")]
        self.play(eu.animate.set_stroke(C_EU, 7), *[o.animate.set_opacity(0.3) for o in others], run_time=c.t(0.1))
        lbl = VGroup(lat("C  Euphrates", 26, color=C_EU, weight=BOLD), am("→ Mesopotamia", 24, color=C_EU)).arrange(DOWN, buff=0.04)
        lbl.move_to(m.ll(46, 15)).set_z_index(7)
        plate = BackgroundRectangle(lbl, color=BG, fill_opacity=0.85, buff=0.08).set_z_index(6)
        self.sfx("pop", -10)
        self.play(FadeIn(VGroup(plate, lbl), shift=UP * 0.15), run_time=c.t(0.1))
        c.until(self.at(c, "ከቻይና"))
        a, b = m.ll(*BABYLON), m.ll(*ZHENGZHOU)
        arc = ArcBetweenPoints(a, b, angle=-0.35)
        dash = DashedVMobject(arc.copy().set_stroke(WHITE, 3), num_dashes=40).set_z_index(5)
        km = ValueTracker(0)
        ro = self.readout("", km, "km", decimals=0, color=INK, size=40)
        ro.move_to(m.ll(79, 44.5))
        self.add(ro)
        self.sfx("whoosh", -12)
        self.play(Create(dash, rate_func=linear), km.animate(rate_func=linear).set_value(EU_KM), run_time=c.t(0.25))
        self.play(Indicate(self.civs["hh"][1], color=C_HH, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ Yangtze: later
    def beat_yangtze(self, c):
        self.clear(c.t(0.05))
        m = china_map(P["cn_w"], P["cn_c"])
        up, down, yz = m.yr_up, m.yr_down, m.yz
        vreg = m.region(VALLEY, C_FARM, 0.35, 2).set_z_index(2)
        self.play(FadeIn(m), FadeIn(up), FadeIn(down), FadeIn(vreg), run_time=c.t(0.08))
        self.play(Create(yz), run_time=c.t(0.1))
        ylab = VGroup(lat("D  Yangtze", 26, color=C_YZ, weight=BOLD), am("ደቡብ ቻይና · south", 20, color=C_YZ)
                      ).arrange(DOWN, buff=0.04)
        ylab.move_to(m.ll(103.5, 24.4)).set_z_index(7)
        self.play(FadeIn(ylab, shift=UP * 0.1), run_time=c.t(0.06))
        c.until(self.at(c, "የቻይና ሥልጣኔ"))
        yr = ValueTracker(1600)
        ro = self.readout("", yr, "BCE", decimals=0, color=C_FARM, size=44)
        cap = am("ሥልጣኔው ይስፋፋል · spreads", 24, color=C_FARM)
        panel = VGroup(ro, cap).arrange(DOWN, buff=0.2)
        panel.move_to(P["panel"] + UP * 1.2) if not PORTRAIT else panel.move_to([L["cx"], -2.0, 0])
        start = Ellipse(width=m.k * 9, height=m.k * 3.6, fill_color=C_FARM, fill_opacity=0.25, stroke_color=C_FARM,
                        stroke_width=2).move_to(m.ll(113.5, 35.4)).set_z_index(2)
        end = Ellipse(width=m.k * 17, height=m.k * 12, fill_color=C_FARM, fill_opacity=0.2, stroke_color=C_FARM,
                      stroke_width=2).move_to(m.ll(113.0, 31.6)).set_z_index(2)
        self.add(ro)
        self.play(FadeIn(start), FadeIn(cap), run_time=c.t(0.06))
        c.until(self.at(c, "በኋላ"))
        self.sfx("whoosh", -12)
        self.play(Transform(start, end), yr.animate.set_value(500), run_time=max(1 / 30, min(c.t(0.2), c.left(0.6))))
        later = am("በኋላ · later", 28, color=C_YZ, weight=BOLD).next_to(ylab, RIGHT, buff=0.3)
        self.play(FadeIn(later, scale=0.6), Indicate(yz, color=C_YZ, scale_factor=1.0), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok: the other two
    def beat_tt_others(self, c):
        m = world_map(P["wd_w"], P["wd_c"])
        eu = m.rivers["euphrates"].set_stroke(C_EU, 6)
        meso = self.civ(m, "meso", "Euphrates → Mesopotamia", C_EU, DOWN, 20)
        hh = self.civ(m, "hh", "China", C_HH, DOWN, 20)
        self.play(FadeIn(m), run_time=c.t(0.06))
        self.sfx("pop", -10)
        self.play(Create(eu), FadeIn(meso), run_time=c.t(0.12))
        a, b = m.ll(*BABYLON), m.ll(*ZHENGZHOU)
        dash = DashedVMobject(ArcBetweenPoints(a, b, angle=-0.4).set_stroke(WHITE, 3), num_dashes=30).set_z_index(5)
        far = lat("≈ 6,280 km", 26, color=INK, weight=BOLD).move_to(m.ll(78, 47)).set_z_index(7)
        self.play(Create(dash), FadeIn(hh), FadeIn(far), run_time=c.t(0.14))
        c.until(self.at(c, "ያንግትዜ"))
        cm = china_map(P["cn_w"], P["cn_c"])
        ylab = VGroup(lat("Yangtze", 22, color=C_YZ, weight=BOLD), am("በኋላ · later", 22, color=C_YZ, weight=BOLD)
                      ).arrange(DOWN, buff=0.04).move_to(cm.ll(103.5, 24.2)).set_z_index(7)
        glow = Ellipse(width=cm.k * 9, height=cm.k * 3.6, fill_color=C_FARM, fill_opacity=0.3, stroke_color=C_FARM,
                       stroke_width=2).move_to(cm.ll(113.5, 35.4)).set_z_index(2)
        end = Ellipse(width=cm.k * 17, height=cm.k * 12, fill_color=C_FARM, fill_opacity=0.2, stroke_color=C_FARM,
                      stroke_width=2).move_to(cm.ll(113.0, 31.6)).set_z_index(2)
        self.play(FadeIn(cm), FadeIn(cm.yr_up), FadeIn(cm.yr_down), FadeIn(glow), run_time=c.t(0.08))
        self.play(Create(cm.yz), FadeIn(ylab), run_time=c.t(0.1))
        self.play(Transform(glow, end), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = VGroup(lat("A = B ?", 30, color=C_HH, weight=BOLD), am("→ ጥያቄውን በደንብ አንብቡ", 30, color=INK)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(lat("origin", 32, color=C_ACC, weight=BOLD), am("(መነሻ ቦታ) → Valley", 32, color=C_FARM, weight=BOLD)
                    ).arrange(RIGHT, buff=0.25)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "ሁለት አማራጮች"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "መነሻ ቦታ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[2], color=C_ACC, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
WHY = {"B": "ወንዙን ብቻ · river only", "C": "Mesopotamia", "D": "በኋላ ተስፋፋ · later"}


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("origin",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "የጥንቷ"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "መነሻ"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("name") as c:
            self.clear(c.t(0.05))
            self.beat_name(c)
        with self.cue("silt") as c:
            self.clear(c.t(0.05))
            self.beat_silt(c)
        with self.cue("valley") as c:
            self.beat_valley(c)
        with self.cue("farm") as c:
            self.beat_farm(c)
        with self.cue("same") as c:
            self.clear(c.t(0.05))
            self.beat_same(c)
        with self.cue("place") as c:
            self.beat_place(c)
        with self.cue("world") as c:
            self.clear(c.t(0.05))
            self.beat_world(c)
        with self.cue("euphrates") as c:
            self.beat_euphrates(c)
        with self.cue("yangtze") as c:
            self.beat_yangtze(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Hwang Ho = Yellow River",
                                "መነሻው → Hwang Ho Valley",
                                "Euphrates → Mesopotamia"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "የጥንት ሥልጣኔዎች የጋራ ስኬት")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("origin",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.18))
            c.until(self.at(c, "መነሻ"))
            self.play(Indicate(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ACC, scale_factor=1.15),
                      run_time=c.t(0.08))
            for i in range(4):
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.2)))
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("name") as c:
            self.clear(0.3)
            self.beat_name(c)
        with self.cue("place") as c:
            self.clear(c.t(0.04))
            self.beat_place(c)
        with self.cue("tt_others") as c:
            self.clear(c.t(0.04))
            self.beat_tt_others(c)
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
