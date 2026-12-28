"""2017 E.C. Biology · Question 8 — the percentages of nitrogen, oxygen and carbon dioxide in exhaled air, in that
order: about 80 %, 16 % and 4 % (answer A).

Biology: inhaled air ≈ 78 % N₂, 21 % O₂, 0.04 % CO₂. In the alveoli some O₂ diffuses into the blood and CO₂ (made by
cell respiration) diffuses out. The body does not use N₂, so it leaves as it came (the paper rounds it to 80 %).
Exhaled air ≈ 78–80 % N₂, 16 % O₂ (only about a quarter of the oxygen was taken), 4 % CO₂ (about 100 × more).
B swaps O₂ and CO₂; C and D make nitrogen small.

What the animation shows:
    * hook: a head breathing out a cloud of coloured gas dots; an O₂ gauge whose needle hunts for the value ("?").
    * trap (B): the belief "the body uses all the oxygen" — a chip on B, O₂ → ≈ 0 ?
    * inhaled air as a 100-ball sample (waffle chart): 78 N₂, 21 O₂, 1 other; CO₂ only 0.04 % (less than one ball),
      with live % readouts.
    * an alveolus over a blood capillary: cyan O₂ dots cross into the blood, orange CO₂ dots come out.
    * building the exhaled sample: the 78 N₂ balls pass straight through (unchanged); of the 21 O₂ balls, 5 drop
      into the blood and 16 reach the exhaled sample (live O₂ 21 → 16 %, "¼ taken"); 4 CO₂ balls come up from
      the blood (live CO₂ 0.04 → 4 %); one ball of water vapour.
    * rescue breathing: 21 % vs 16 % O₂ bars — three quarters of the oxygen is still there.
    * answer A, why B / C / D fail, exam tip, recap, next: Question 9.
Colour code: nitrogen → slate · oxygen → cyan · carbon dioxide → orange · water vapour → pale blue · blood → rose ·
alveolus → pink.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_N2 = "#94A3B8"      # nitrogen
C_O2 = "#22D3EE"      # oxygen
C_CO2 = "#FB923C"     # carbon dioxide
C_H2O = "#BFDBFE"     # water vapour
C_OT = "#4B5563"      # other gases (argon …)
C_BLOOD = "#BE123C"   # blood capillary
C_ALV = "#F9A8D4"     # alveolus
C_SKIN = "#D9A877"
FPS = 1 / 30

_vs.SUB_COLOURS += [(r"N₂|nitrogen|ናይትሮጅን", C_N2), (r"O₂|oxygen|ኦክስጅን", C_O2),
                    (r"CO₂|carbon dioxide|respiration", C_CO2), (r"alveoli", C_ALV)]

N_IN = dict(N2=78, O2=21, CO2=0, H2O=0, OT=1)
N_EX = dict(N2=78, O2=16, CO2=4, H2O=1, OT=1)
ORDER = ("N2", "O2", "CO2", "H2O", "OT")
COL = dict(N2=C_N2, O2=C_O2, CO2=C_CO2, H2O=C_H2O, OT=C_OT)
LBL = dict(N2="N₂", O2="O₂", CO2="CO₂")


def ball(col, r):
    return Dot(radius=r, color=col).set_stroke(BG, 1.5)


class Sample:
    """a 10 × 10 waffle of 100 slots (1 slot = 1 %) in a rounded jar; slots fill from the bottom-left."""

    def __init__(self, center, step=0.25, r=0.095, title=None):
        self.c = np.array(center, dtype=float)
        self.step, self.r = step, r
        w = 10 * step + 0.3
        self.jar = RoundedRectangle(corner_radius=0.2, width=w, height=w, fill_color="#121722", fill_opacity=1,
                                    stroke_color=DIM, stroke_width=3).move_to(self.c)
        self.slots = VGroup(*[Circle(radius=r, stroke_color="#2A3140", stroke_width=1.5).move_to(self.pos(k))
                              for k in range(100)])
        self.title = title

    def pos(self, k):
        i, j = divmod(k, 10)
        return self.c + self.step * np.array([j - 4.5, i - 4.5, 0])

    def balls(self, counts, start=0):
        """dict kind → VGroup of balls placed in slot order (ORDER)."""
        out, k = {}, start
        for kind in ORDER:
            n = counts.get(kind, 0)
            out[kind] = VGroup(*[ball(COL[kind], self.r).move_to(self.pos(k + m)) for m in range(n)])
            k += n
        return out


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def head(self, s=1.0):
        h = Circle(radius=0.85, fill_color=C_SKIN, fill_opacity=1, stroke_color="#8A5A35", stroke_width=4)
        hair = Arc(radius=0.88, start_angle=PI * 0.35, angle=PI * 0.9, stroke_color="#1F2937", stroke_width=16)
        eye = Dot(h.get_center() + RIGHT * 0.38 + UP * 0.22, radius=0.07, color="#1F2937")
        mouth = Circle(radius=0.11, fill_color="#7F1D1D", fill_opacity=1, stroke_width=0).move_to(
            h.get_center() + RIGHT * 0.62 + DOWN * 0.3)
        neck = Rectangle(width=0.5, height=0.45, fill_color=C_SKIN, fill_opacity=1, stroke_width=0).next_to(h, DOWN, buff=-0.1)
        body = RoundedRectangle(corner_radius=0.35, width=1.8, height=0.8, fill_color="#334155", fill_opacity=1,
                                stroke_width=0).next_to(neck, DOWN, buff=-0.05)
        g = VGroup(body, neck, h, hair, eye, mouth).scale(s)
        g.mouth = mouth
        return g

    def gauge(self, r=1.1):
        arc = Arc(radius=r, start_angle=PI, angle=-PI, stroke_color=DIM, stroke_width=8)
        band = Arc(radius=r, start_angle=PI, angle=-PI * 0.75, stroke_color=C_O2, stroke_width=8, stroke_opacity=0.5)
        ticks = VGroup()
        for v in (0, 7, 14, 21):
            a = PI - PI * v / 28
            p = np.array([np.cos(a), np.sin(a), 0])
            ticks.add(VGroup(Line(p * (r - 0.12), p * (r + 0.05), stroke_width=3, color=INK),
                             lat(str(v), 20, color=DIM).move_to(p * (r + 0.32))))
        lab = VGroup(lat("O₂", 34, weight=BOLD, color=C_O2), lat("%", 26, color=C_O2)).arrange(RIGHT, buff=0.06)
        lab.move_to(DOWN * 0.35)
        return VGroup(arc, band, ticks, lab)

    def beat_hook(self, c):
        if PORTRAIT:
            hd = self.head(1.0).move_to([L["cx"] - 1.6, 3.0, 0])
            gpos = np.array([L["cx"] + 0.2, -0.3, 0])
        else:
            hd = self.head(1.25).move_to([-4.2, 0.6, 0])
            gpos = np.array([3.6, 0.3, 0])
        self.play(FadeIn(hd, shift=RIGHT * 0.3), run_time=c.t(0.08))
        m = hd.mouth.get_center()
        rng = np.random.default_rng(4)
        st = dict(t=0.0)
        kinds = [C_N2] * 16 + [C_O2] * 4 + [C_CO2] * 2
        cloud = VGroup(*[Dot(radius=0.08, color=k) for k in kinds])
        par = [(rng.uniform(0, 1), rng.uniform(-0.5, 0.5), rng.uniform(0, TAU)) for _ in kinds]
        reach = 3.3 if not PORTRAIT else 3.4

        def upd(g, dt):
            st["t"] += dt
            for d, (ph, dy, w) in zip(g, par):
                u = (ph + 0.22 * st["t"]) % 1.0
                d.move_to(m + np.array([0.15 + reach * u, dy * (0.3 + 1.6 * u) + 0.12 * np.sin(3 * st["t"] + w), 0]))
                d.set_opacity(1 - 0.75 * u)
        cloud.add_updater(upd)
        upd(cloud, 0)
        self.add(cloud)
        self.wait(0.6)
        g = self.gauge(1.2).move_to(gpos)
        if not PORTRAIT:
            g.scale(1.45)
        tr = ValueTracker(10.0)
        nl_len = 0.8 * g[0].radius * (1.45 if not PORTRAIT else 1.0)
        needle = always_redraw(lambda: Line(g[0].get_arc_center(), g[0].get_arc_center() + nl_len * np.array(
            [np.cos(PI - PI * tr.get_value() / 28), np.sin(PI - PI * tr.get_value() / 28), 0]),
            stroke_width=7, color=WHITE))
        hub = Dot(g[0].get_arc_center(), radius=0.09, color=WHITE)
        q = lat("?", 80, weight=BOLD, color=C_ACC).next_to(g, RIGHT if not PORTRAIT else RIGHT, buff=0.3)
        c.until(self.at(c, "ምን ያህል", early=0.3))
        self.sfx("pop", -10)
        self.play(FadeIn(g), FadeIn(needle), FadeIn(hub), run_time=0.5)
        self.play(tr.animate.set_value(2), run_time=0.6, rate_func=smooth)
        self.play(tr.animate.set_value(19), FadeIn(q, scale=0.5), run_time=0.8, rate_func=smooth)
        self.play(tr.animate.set_value(8), run_time=0.7, rate_func=smooth)
        c.until(self.at(c, "መልሱ", early=0.2))
        self.play(tr.animate.set_value(14), Wiggle(q), run_time=max(FPS, min(1.2, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ question
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.38))
        c.until(self.at(c, "በቅደም", early=0.3))
        boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.06, corner_radius=0.06) for g in self.q_hl])
        if len(boxes):
            self.play(Create(boxes), run_time=0.4)
            self.play(Wiggle(boxes), run_time=max(FPS, min(0.8, c.left(0.5))))
            self.play(FadeOut(boxes), run_time=0.2)
        self.wait(max(FPS, c.left(0.5)))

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

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_trap(self, c):
        o = self.opts
        c.until(self.at(c, "ሰውነታችን", early=0.2))
        chip = self.row_chip(1, [am("'O₂ በሙሉ ይወሰዳል'", 26, weight=BOLD, color=C_O2), mtx(r"\Rightarrow", INK, 34),
                                 lat("O₂ ≈ 0 ?", 28, weight=BOLD, color=C_ACC)], color=C_ACC)
        self.play(*[o[j].animate.set_opacity(0.4) for j in (0, 2, 3)], o[1][0].animate.set_stroke(C_ACC, width=5),
                  run_time=0.4)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ይህ ቢን", early=0.2))
        self.play(Wiggle(o[1][1]), Indicate(chip[1][-1], color=WHITE, scale_factor=1),
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ the lab
    def geom(self):
        if PORTRAIT:
            return dict(inj=[L["cx"] - 1.65, 3.4, 0], exj=[L["cx"] + 1.65, 3.4, 0], alv=[L["cx"], -0.85, 0],
                        step=0.24, r=0.09, ar=0.7)
        return dict(inj=[-4.9, 1.2, 0], exj=[4.9, 1.2, 0], alv=[0, 1.45, 0], step=0.3, r=0.115, ar=1.1)

    def readouts(self, S, vals, decs):
        trs, rows = {}, VGroup()
        for kind in ("N2", "O2", "CO2"):
            trs[kind] = ValueTracker(vals[kind])
            num = self.readout("", trs[kind], "%", decimals=decs[kind], color=COL[kind], size=38 if not PORTRAIT else 29)
            rows.add(VGroup(ball(COL[kind], 0.1), lat(LBL[kind], 34 if not PORTRAIT else 26, weight=BOLD,
                                                       color=COL[kind]), num).arrange(RIGHT, buff=0.15))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12 if not PORTRAIT else 0.07)
        rows.next_to(S.jar, DOWN, buff=0.22)
        return trs, rows

    def jar_title(self, S, en, amh):
        if PORTRAIT:
            t = am(amh, 24, weight=BOLD)
        else:
            t = VGroup(am(amh, 30, weight=BOLD), lat(f"({en})", 26, color=DIM)).arrange(RIGHT, buff=0.32)
        return t.next_to(S.jar, UP, buff=0.15)

    def beat_inhaled(self, c, tt=False):
        g = self.G = self.geom()
        S = self.SI = Sample(g["inj"], g["step"], g["r"])
        self.ti = self.jar_title(S, "inhaled", "የምንስበው አየር")
        legend = VGroup(Dot(radius=g["r"], color=INK), lat("= 1%", 24, color=DIM)).arrange(RIGHT, buff=0.1)
        legend.next_to(S.jar, RIGHT, buff=0.15).align_to(S.jar, UP)
        if not PORTRAIT:
            self.ti.align_to(S.jar, LEFT)
        self.bi = S.balls(N_IN)
        self.tri, self.roi = self.readouts(S, dict(N2=0, O2=0, CO2=0), dict(N2=0, O2=0, CO2=2))
        if tt:
            self.add(S.jar, S.slots, self.ti, *self.bi.values())
            for k, v in dict(N2=78, O2=21, CO2=0.04).items():
                self.tri[k].set_value(v)
            self.add(self.roi)
            return
        self.play(FadeIn(S.jar), FadeIn(S.slots), FadeIn(self.ti, shift=DOWN * 0.15),
                  *([] if PORTRAIT else [FadeIn(legend)]), run_time=c.t(0.08))
        self.frozen(self.roi, FadeIn(self.roi), run_time=0.3)
        c.until(self.at(c, "ሰባ ስምንት", early=0.3))
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[FadeIn(b, scale=0.3) for b in self.bi["N2"]], lag_ratio=0.02),
                  self.tri["N2"].animate.set_value(78), run_time=c.t(0.15))
        c.until(self.at(c, "ሃያ አንድ", early=0.3))
        self.play(LaggedStart(*[FadeIn(b, scale=0.3) for b in self.bi["O2"]], lag_ratio=0.04),
                  self.tri["O2"].animate.set_value(21), FadeIn(self.bi["OT"]), run_time=c.t(0.1))
        c.until(self.at(c, "በጣም ትንሽ", early=0.3))
        self.play(self.tri["CO2"].animate.set_value(0.04), run_time=0.6)
        tiny = VGroup(lat("< 1", 26, weight=BOLD, color=C_CO2), Dot(radius=0.07, color=C_CO2)).arrange(RIGHT, buff=0.08)
        tiny.next_to(self.roi[2], RIGHT, buff=0.25)
        self.play(FadeIn(tiny, shift=LEFT * 0.15), Circumscribe(self.roi[2], color=C_CO2),
                  run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.tiny = tiny

    def alveolus(self):
        g = self.G
        p = np.array(g["alv"])
        r = g["ar"]
        sac = Circle(radius=r, fill_color="#2A1424", fill_opacity=1, stroke_color=C_ALV, stroke_width=5).move_to(p)
        cap_y = p[1] - r - 0.45
        cap = RoundedRectangle(corner_radius=0.22, width=2 * r + 1.2, height=0.5, fill_color=C_BLOOD, fill_opacity=0.85,
                               stroke_width=0).move_to([p[0], cap_y, 0])
        cells = VGroup(*[Ellipse(width=0.26, height=0.14, fill_color="#FDA4AF", fill_opacity=0.9, stroke_width=0)
                         .move_to([p[0] - r - 0.3 + k * (2 * r + 0.6) / 5, cap_y, 0]) for k in range(6)])
        la = lat("alveolus", 26, weight=BOLD, color=C_ALV).next_to(sac, UP, buff=0.1)
        lb = am("ደም (blood)", 24, weight=BOLD, color="#FDA4AF")
        if PORTRAIT:
            lb.next_to(cap, RIGHT, buff=0.12)
        else:
            lb.next_to(cap, DOWN, buff=0.08)
        self.sac, self.cap = sac, cap
        return VGroup(sac, cap, cells, la, lb)

    def beat_alveoli(self, c):
        A = self.ALV = self.alveolus()
        self.play(FadeIn(A[0], scale=0.8), FadeIn(A[3]), run_time=c.t(0.08))
        self.play(FadeIn(A[1]), FadeIn(A[2]), FadeIn(A[4]), run_time=c.t(0.06))
        p, r = self.sac.get_center(), self.G["ar"]
        cy = self.cap.get_y()
        c.until(self.at(c, "ኦክስጅን ወደ ደም", early=0.3))
        o2 = VGroup(*[ball(C_O2, 0.09).move_to(p + np.array([-0.45 + 0.3 * k, 0.15 * (-1) ** k, 0])) for k in range(4)])
        self.play(FadeIn(o2, scale=0.5), run_time=0.3)
        arr_o = Arrow(p + LEFT * 0.35 + DOWN * (r - 0.2), [p[0] - 0.35, cy + 0.1, 0], buff=0, color=C_O2, stroke_width=6,
                      max_tip_length_to_length_ratio=0.3)
        self.play(*[b.animate.move_to([p[0] - 0.6 + 0.25 * k, cy, 0]) for k, b in enumerate(o2)], GrowArrow(arr_o),
                  run_time=c.t(0.14))
        c.until(self.at(c, "ካርቦን ዳይኦክሳይድ", early=0.3))
        co2 = VGroup(*[ball(C_CO2, 0.09).move_to([p[0] + 0.25 + 0.25 * k, cy, 0]) for k in range(3)])
        self.play(FadeIn(co2, scale=0.5), run_time=0.3)
        arr_c = Arrow([p[0] + 0.4, cy + 0.15, 0], p + RIGHT * 0.4 + DOWN * (r - 0.25), buff=0, color=C_CO2, stroke_width=6,
                      max_tip_length_to_length_ratio=0.3)
        self.play(*[b.animate.move_to(p + np.array([0.15 + 0.25 * k, 0.1 * (-1) ** k, 0])) for k, b in enumerate(co2)],
                  GrowArrow(arr_c), run_time=c.t(0.14))
        self.wait(max(FPS, c.left(0.5)))
        self.alv_demo = VGroup(o2, co2)
        self.alv_arrows = VGroup(arr_o, arr_c)

    def show_exhaled(self, rt):
        g = self.G
        S = self.SE = Sample(g["exj"], g["step"], g["r"])
        self.te = self.jar_title(S, "exhaled", "የምናስወጣው አየር")
        if not PORTRAIT:
            self.te.align_to(S.jar, RIGHT)
        self.be = S.balls(N_EX)
        self.tre, self.roe = self.readouts(S, dict(N2=0, O2=0, CO2=0), dict(N2=0, O2=0, CO2=2))
        self.play(FadeIn(S.jar), FadeIn(S.slots), FadeIn(self.te, shift=DOWN * 0.15), run_time=rt)
        self.frozen(self.roe, FadeIn(self.roe), run_time=0.3)

    def note_at(self, m):
        """side notes: under the alveolus (16:9) or left of it (9:16), never in the subtitle band."""
        if PORTRAIT:
            m.scale_to_fit_width(min(m.width, 1.9))
            return m.next_to(self.sac, LEFT, buff=0.25)
        return m.next_to(self.ALV, DOWN, buff=0.3)

    def beat_nitrogen(self, c, tt=False):
        if tt:
            self.beat_inhaled(c, tt=True)
            A = self.ALV = self.alveolus()
            self.play(FadeIn(A), run_time=c.t(0.06))
            self.show_exhaled(c.t(0.06))
        else:
            self.drop(self.alv_demo, getattr(self, "tiny", None), rt=0.3)
            self.show_exhaled(c.t(0.06))
        # N₂ passes straight through, unchanged
        c.until(self.at(c, "ስለዚህ", early=0.4))
        src = self.bi["N2"]
        moving = src.copy()
        self.sfx("whoosh", -12)
        self.play(*[m.animate(path_arc=-0.7).move_to(t) for m, t in zip(moving, self.be["N2"])],
                  self.tre["N2"].animate.set_value(78), run_time=c.t(0.25), rate_func=smooth)
        self.remove(moving)
        self.add(self.be["N2"])
        same = VGroup(VGroup(lat("N₂", 30, weight=BOLD, color=C_N2), am("አይቀየርም", 28, weight=BOLD)).arrange(RIGHT, buff=0.12),
                      lat("78% ≈ 80%", 26, color=C_N2)).arrange(DOWN, buff=0.1)
        self.note_at(same)
        self.play(FadeIn(same, shift=UP * 0.15), run_time=0.45)
        self.play(Circumscribe(self.roe[0], color=C_N2), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.n2_note = same

    def beat_oxygen(self, c):
        self.drop(self.n2_note, rt=0.25)
        src = self.bi["O2"]
        moving = src.copy()
        keep, take = moving[:16], moving[16:]
        cy = self.cap.get_y()
        px = self.sac.get_x()
        self.sfx("whoosh", -12)
        # all 21 arrive in the alveolus first
        self.play(*[m.animate(path_arc=-0.5).move_to(self.sac.get_center() + 0.55 * self.G["ar"] * np.array(
            [np.cos(TAU * k / 21), np.sin(TAU * k / 21), 0])) for k, m in enumerate(moving)], run_time=c.t(0.14))
        c.until(self.at(c, "ወደ አስራ ስድስት", early=0.4))
        self.play(*[m.animate.move_to([px - 0.7 + 0.35 * k, cy, 0]) for k, m in enumerate(take)],
                  self.tre["O2"].animate.set_value(0), run_time=0.6)
        self.play(*[m.animate(path_arc=-0.5).move_to(t) for m, t in zip(keep, self.be["O2"])],
                  self.tre["O2"].animate.set_value(16), run_time=c.t(0.16))
        self.remove(*keep)
        self.add(self.be["O2"])
        quarter = VGroup(lat("5 / 21", 30, weight=BOLD, color=C_O2), mtx(r"\approx", INK, 34),
                         mtx(r"\tfrac{1}{4}", C_O2, 44), am("ብቻ", 28, weight=BOLD)).arrange(RIGHT, buff=0.12)
        self.note_at(quarter)
        c.until(self.at(c, "አንድ አራተኛ", early=0.4))
        self.play(FadeIn(quarter, shift=UP * 0.15), Indicate(take, color=WHITE, scale_factor=1.2), run_time=0.6)
        self.play(Circumscribe(self.roe[1], color=C_O2), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.o2_note, self.o2_taken = quarter, take

    def beat_co2(self, c, tt=False):
        self.play(FadeOut(self.o2_taken), FadeOut(self.o2_note), run_time=c.t(0.04))
        cy = self.cap.get_y()
        px = self.sac.get_x()
        co2 = VGroup(*[ball(C_CO2, self.G["r"]).move_to([px - 0.45 + 0.3 * k, cy, 0]) for k in range(4)])
        self.play(FadeIn(co2, scale=0.4), run_time=0.35)
        c.until(self.at(c, "ወደ አራት", early=0.4))
        self.sfx("whoosh", -12)
        self.play(*[m.animate(path_arc=0.6).move_to(t) for m, t in zip(co2, self.be["CO2"])],
                  self.tre["CO2"].animate.set_value(4), run_time=c.t(0.2))
        self.remove(co2)
        self.add(self.be["CO2"])
        self.play(FadeIn(self.be["H2O"], scale=0.4), FadeIn(self.be["OT"], scale=0.4), run_time=0.3)
        resp = VGroup(am("ሴሎች", 26, weight=BOLD, color=C_CO2), lat("(respiration)", 22, color=C_CO2)
                      ).arrange(DOWN, buff=0.04)
        self.note_at(resp)
        x100 = VGroup(lat("0.04%", 28, weight=BOLD, color=C_CO2), mtx(r"\rightarrow", INK, 34),
                      lat("4%", 32, weight=BOLD, color=C_CO2), mtx(r"\times 100", C_CO2, 36)).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            x100.scale_to_fit_width(min(x100.width, 2.15)).next_to(self.sac, RIGHT, buff=0.25)
        else:
            x100.next_to(resp, DOWN, buff=0.2)
        c.until(self.at(c, "ሪስፓይሬሽን", early=0.6))
        self.play(FadeIn(resp, shift=UP * 0.15), run_time=0.4)
        self.play(FadeIn(x100, shift=UP * 0.15), run_time=0.45)
        self.play(Circumscribe(self.roe[2], color=C_CO2), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ rescue breathing
    def beat_rescue(self, c):
        self.clear(c.t(0.05))
        w = 5.4 if not PORTRAIT else 3.6
        x0 = -6.2 if not PORTRAIT else L["cx"] - 2.2
        u = w / 21

        big = not PORTRAIT

        def bar(val, y, title):
            b = Rectangle(width=val * u, height=0.8 if big else 0.6, fill_color=C_O2, fill_opacity=0.85, stroke_width=0)
            b.move_to([x0, y, 0], aligned_edge=LEFT)
            t = am(title, 32 if big else 28, weight=BOLD).next_to(b, UP, buff=0.12).align_to(b, LEFT)
            v = lat(f"{val}% O₂", 40 if big else 32, weight=BOLD, color=C_O2).next_to(b, RIGHT, buff=0.2)
            return VGroup(b, t, v)
        y1, y2 = (1.5, -0.5) if not PORTRAIT else (4.2, 2.8)
        b1 = bar(21, y1, "የምንስበው (inhaled)")
        b2 = bar(16, y2, "የምናስወጣው (exhaled)")
        self.play(GrowFromEdge(b1[0], LEFT), FadeIn(b1[1]), FadeIn(b1[2]), run_time=c.t(0.12))
        self.play(GrowFromEdge(b2[0], LEFT), FadeIn(b2[1]), FadeIn(b2[2]), run_time=c.t(0.12))
        frac_l = VGroup(mtx(r"\tfrac{16}{21}", C_O2, 50), mtx(r"\approx", INK, 40), mtx(r"\tfrac{3}{4}", C_O2, 50),
                        am("ይቀራል", 30, weight=BOLD)).arrange(RIGHT, buff=0.15)
        frac_l.next_to(b2, DOWN, buff=0.35).align_to(b2[0], LEFT)
        self.play(FadeIn(frac_l, shift=UP * 0.15), run_time=0.45)
        # mouth-to-mouth: two heads, the exhaled breath crosses
        h1 = self.head(0.6 if PORTRAIT else 0.85)
        h2 = self.head(0.6 if PORTRAIT else 0.85).flip(UP)
        pair = VGroup(h1, h2).arrange(RIGHT, buff=1.6 if PORTRAIT else 1.4)
        pair.move_to([4.4, 0.2, 0] if not PORTRAIT else [L["cx"], 0.1, 0])
        arr = Arrow(h1.mouth.get_center() + RIGHT * 0.1, h2.mouth.get_center() + LEFT * 0.1, buff=0.05, color=C_O2,
                    stroke_width=6, max_tip_length_to_length_ratio=0.25)
        lab = lat("16% O₂", 32, weight=BOLD, color=C_O2).next_to(pair, UP, buff=0.2).set_x(arr.get_x())
        c.until(self.at(c, "ሕይወት", early=0.4))
        self.play(FadeIn(pair, shift=UP * 0.2), run_time=0.45)
        self.play(GrowArrow(arr), FadeIn(lab), run_time=0.45)
        ok = VGroup(check_mark(C_GOOD, r=0.24), am("በቂ ኦክስጅን አለ", 28, weight=BOLD, color=C_GOOD)).arrange(RIGHT, buff=0.15)
        ok.next_to(pair, DOWN, buff=0.35)
        c.until(self.at(c, "አስራ ስድስት", early=0.3))
        self.sfx("ding", -10)
        self.play(FadeIn(ok, scale=0.7), Indicate(b2[2], color=WHITE, scale_factor=1), run_time=0.5)
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = o[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        cb = self.row_chip(1, [lat("O₂", 26, weight=BOLD, color=C_O2), mtx(r"\leftrightarrow", INK, 34),
                               lat("CO₂", 26, weight=BOLD, color=C_CO2), am("ተገላብጠዋል", 24, weight=BOLD)], color=C_BAD)
        cc = [self.row_chip(i, [lat("N₂", 26, weight=BOLD, color=C_N2), am("ትልቁ ነው (≈ 80%)", 24, weight=BOLD)], color=C_BAD)
              for i in (2, 3)]
        c.until(self.at(c, "ቢ ", early=0.2))
        self.sfx("pop", -14)
        self.play(o[1].animate.set_opacity(1), FadeIn(cb, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ሲ እና", early=0.2))
        for i, ch in zip((2, 3), cc):
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ tip
    def tip_body(self, short=False):
        def row(kind, a, b, note):
            return VGroup(ball(COL[kind], 0.12), lat(LBL[kind], 36, weight=BOLD, color=COL[kind]),
                          lat(a, 32, weight=BOLD), mtx(r"\rightarrow", INK, 40), lat(b, 34, weight=BOLD, color=COL[kind]),
                          am(note, 28, color=DIM)).arrange(RIGHT, buff=0.2)
        if short:
            big = VGroup(lat("80", 72, weight=BOLD, color=C_N2), lat("·", 60, color=DIM), lat("16", 72, weight=BOLD, color=C_O2),
                         lat("·", 60, color=DIM), lat("4", 72, weight=BOLD, color=C_CO2)).arrange(RIGHT, buff=0.25)
            leg = VGroup(lat("N₂", 30, weight=BOLD, color=C_N2), lat("O₂", 30, weight=BOLD, color=C_O2),
                         lat("CO₂", 30, weight=BOLD, color=C_CO2)).arrange(RIGHT, buff=0.9)
            return [big, leg]
        return [row("N2", "78%", "78%", "አይቀየርም"), row("O2", "21%", "16%", "ትንሽ ይቀንሳል"),
                row("CO2", "0.04%", "4%", "በጣም ይጨምራል")]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


VERDICT = {"A": True, "B": False, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("exhaled air", "respectively"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("inhaled") as c:
            self.clear(c.t(0.05))
            self.beat_inhaled(c)
        with self.cue("alveoli") as c:
            self.beat_alveoli(c)
        with self.cue("nitrogen") as c:
            self.beat_nitrogen(c)
        with self.cue("oxygen") as c:
            self.beat_oxygen(c)
        with self.cue("co2") as c:
            self.beat_co2(c)
        with self.cue("rescue") as c:
            self.beat_rescue(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["N₂ ≈ 80% — አይቀየርም",
                                "O₂ ≈ 16% · CO₂ ≈ 4%",
                                "መልሱ A"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "exhaled air tests · water vapour & CO₂")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("exhaled air", "respectively"))
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            boxes = VGroup(*[SurroundingRectangle(g, color=C_BAD, buff=0.05, corner_radius=0.05) for g in self.q_hl])
            if len(boxes):
                self.play(Create(boxes), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("nitrogen") as c:
            self.clear(c.t(0.05))
            self.beat_nitrogen(c, tt=True)
        with self.cue("oxygen") as c:
            self.beat_oxygen(c)
        with self.cue("co2") as c:
            self.beat_co2(c, tt=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_card(c, "አስታውሱ", self.tip_body(short=True))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 9", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
