"""2018 E.C. Physics (Version 1) · Question 2 — distance vs displacement (two students, short cut vs road round a hill).

Demo numbers (chosen for the animation, said on screen as "ለምሳሌ"):
    school → home straight line = 400 m; the road is a half-circle round the hill, r = 200 m → π·200 ≈ 628 m.
    What-if: B walks back to school → distance 2·628 ≈ 1256 m, displacement 0.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]
C_A = C_VX            # student A (short cut) — blue
C_B = "#F472B6"       # student B (road round the hill) — pink
C_DISP = C_VEL        # displacement vector — green, everywhere
C_HILL = "#3F6212"
D_STRAIGHT, D_ROAD = 400.0, 628.0        # m  (π·200 ≈ 628, the number said in the narration)

if PORTRAIT:
    M = dict(cx=-0.3, base=0.2, R=3.0, icon=0.85, read=(UP * 4.7), font=24)
else:
    M = dict(cx=0.0, base=-0.95, R=4.2, icon=0.95, read=(UP * 3.25), font=26)
S_PT = np.array([M["cx"] - M["R"], M["base"], 0])
H_PT = np.array([M["cx"] + M["R"], M["base"], 0])
CEN = np.array([M["cx"], M["base"], 0])


def school_icon(s=1.0):
    body = Rectangle(width=1.0, height=0.62, fill_color="#E5E7EB", fill_opacity=1, stroke_color=BG, stroke_width=2)
    roof = Triangle(fill_color="#B91C1C", fill_opacity=1, stroke_width=0).stretch_to_fit_width(1.15).stretch_to_fit_height(0.35)
    roof.next_to(body, UP, buff=0)
    door = Rectangle(width=0.2, height=0.3, fill_color="#334155", fill_opacity=1, stroke_width=0).align_to(body, DOWN)
    wins = VGroup(*[Square(0.14, fill_color="#60A5FA", fill_opacity=1, stroke_width=0).move_to(body.get_center() + RIGHT * d + UP * 0.08)
                    for d in (-0.3, 0.3)])
    pole = Line(roof.get_top(), roof.get_top() + UP * 0.45, color=INK, stroke_width=3)
    flag = VGroup(*[Rectangle(width=0.26, height=0.06, fill_color=col, fill_opacity=1, stroke_width=0)
                    for col in ("#16A34A", "#FACC15", "#DC2626")]).arrange(DOWN, buff=0).next_to(pole.get_end(), RIGHT, buff=0, aligned_edge=UP)
    return VGroup(body, roof, door, wins, pole, flag).scale(s)


def home_icon(s=1.0):
    body = Square(0.62, fill_color="#FDE68A", fill_opacity=1, stroke_color=BG, stroke_width=2)
    roof = Triangle(fill_color="#92400E", fill_opacity=1, stroke_width=0).stretch_to_fit_width(0.85).stretch_to_fit_height(0.38)
    roof.next_to(body, UP, buff=0)
    door = Rectangle(width=0.18, height=0.3, fill_color="#78350F", fill_opacity=1, stroke_width=0).align_to(body, DOWN)
    return VGroup(body, roof, door).scale(s)


def walker(letter, color, s=1.0):
    d = Circle(radius=0.26, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    return VGroup(d, lat(letter, 24, color=BG, weight=BOLD).move_to(d)).scale(s).set_z_index(8)


def road_point(u):
    """u ∈ [0, 1]: school → over the half-circle → home; u ∈ [1, 2]: back again."""
    th = PI * (1 - u) if u <= 1 else PI * (u - 1)
    return CEN + M["R"] * np.array([np.cos(th), np.sin(th), 0])


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2018 E.C. · Physics · Version 1 · Q2"

    # ------------------------------------------------------------------ the map
    def build_map(self):
        R = M["R"]
        self.tA, self.tB = ValueTracker(0), ValueTracker(0)
        self.school = school_icon(M["icon"]).next_to(S_PT, DOWN, buff=0.12)
        self.home = home_icon(M["icon"]).next_to(H_PT, DOWN, buff=0.12)
        hill = VMobject(fill_color=C_HILL, fill_opacity=1, stroke_color="#65A30D", stroke_width=3)
        w, hh = R * 0.55, R * 0.42
        hill.set_points_smoothly([CEN + LEFT * w, CEN + LEFT * w * 0.5 + UP * hh * 0.75, CEN + UP * hh,
                                  CEN + RIGHT * w * 0.5 + UP * hh * 0.75, CEN + RIGHT * w]).add_line_to(CEN + LEFT * w)
        self.hill = VGroup(hill, am("ኮረብታ", M["font"] - 4, color="#D9F99D").move_to(CEN + UP * hh * 0.45))
        self.path_A = DashedLine(S_PT, H_PT, color=C_A, stroke_width=5, dash_length=0.14)
        self.path_B = Arc(radius=R, start_angle=PI, angle=-PI, arc_center=CEN, color=C_B, stroke_width=7)
        self.road_bg = Arc(radius=R, start_angle=PI, angle=-PI, arc_center=CEN, color="#4B5563", stroke_width=22)
        self.wA = walker("A", C_A, M["icon"])
        self.wB = walker("B", C_B, M["icon"])
        self.wA.add_updater(lambda m: m.move_to(S_PT + (H_PT - S_PT) * self.tA.get_value()))
        self.wB.add_updater(lambda m: m.move_to(road_point(self.tB.get_value())))
        self.wA.update(); self.wB.update()
        # live odometers
        def odo(letter, color, fn):
            lbl = VGroup(lat(letter, M["font"] + 4, color=color, weight=BOLD), lat("distance =", M["font"], color=DIM))
            lbl.arrange(RIGHT, buff=0.15)
            num = DecimalNumber(1256, num_decimal_places=0, group_with_commas=False, font_size=M["font"] * 1.6, color=color)
            unit = lat("m", M["font"], color=color)
            g = VGroup(lbl, num, unit)
            num.next_to(lbl, RIGHT, buff=0.15); unit.next_to(num, RIGHT, buff=0.08)   # laid out at its widest (1256)
            g.fn = fn
            return g
        self.odoA = odo("A", C_A, lambda: D_STRAIGHT * self.tA.get_value())
        self.odoB = odo("B", C_B, lambda: D_ROAD * self.tB.get_value())
        if PORTRAIT:
            VGroup(self.odoA, self.odoB).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(M["read"] + RIGHT * M["cx"])
        else:
            self.odoA.to_corner(UL, buff=0.45)
            self.odoB.to_corner(UR, buff=0.45)
        for o in (self.odoA, self.odoB):       # now go live
            lbl, num, unit = o
            num.add_updater(lambda m, o=o: m.set_value(o.fn()).next_to(o[0], RIGHT, buff=0.15))
            unit.add_updater(lambda m, o=o: m.next_to(o[1], RIGHT, buff=0.08))
            num.update(); unit.update()
        scale = Line(S_PT + DOWN * 0.0, H_PT, stroke_width=0)
        self.scale_lbl = VGroup(
            DoubleArrow(S_PT + DOWN * (1.0 * M["icon"] + 0.35), H_PT + DOWN * (1.0 * M["icon"] + 0.35), buff=0, color=DIM,
                        stroke_width=3, tip_length=0.18),
            lat("400 m", M["font"], color=INK, weight=BOLD))
        self.scale_lbl[1].next_to(self.scale_lbl[0], DOWN, buff=0.08)
        del scale

    def disp_arrow(self, tracker_pt, color=C_DISP, width=8):
        def make():
            p = tracker_pt()
            if np.linalg.norm(p - S_PT) < 0.05:
                return Dot(S_PT, radius=0.01, fill_opacity=0, stroke_width=0)
            return Arrow(S_PT, p, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.12,
                         tip_length=0.28).set_z_index(6)
        return always_redraw(make)

    # ------------------------------------------------------------------ beats
    def beat_hook(self, c, f=1.0):
        R = 1.9 if not PORTRAIT else 1.6
        cen = L["cx"] * RIGHT + DOWN * (0.2 if not PORTRAIT else 0.6)
        s, h = cen + LEFT * R, cen + RIGHT * R
        sc, ho = school_icon(0.7).next_to(s, DOWN, buff=0.1), home_icon(0.7).next_to(h, DOWN, buff=0.1)
        la = Line(s, h, color=C_A, stroke_width=6)
        lb = Arc(radius=R, start_angle=PI, angle=-PI, arc_center=cen, color=C_B, stroke_width=6)
        a, b = walker("A", C_A, 0.8).move_to(s), walker("B", C_B, 0.8).move_to(s)
        title = am("ማን ብዙ ተጓዘ?", L["title"] - 4, weight=BOLD).to_edge(UP, buff=1.4 if PORTRAIT else 0.7).set_x(L["cx"])
        self.sfx("whoosh", -8)
        self.play(FadeIn(sc), FadeIn(ho), FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.2 * f))
        self.play(Create(la), Create(lb), MoveAlongPath(a, la), MoveAlongPath(b, lb), run_time=c.t(0.55 * f), rate_func=linear)
        self.hook = VGroup(title, sc, ho, la, lb, a, b)

    def beat_hook_q(self, c, f=1.0):
        q1 = MathTex(r"\text{distance}", "=", "?", font_size=54)
        q2 = MathTex(r"\text{displacement}", "=", "?", font_size=54)
        q1[2].set_color(C_ACCENT); q2[2].set_color(C_ACCENT); q2[0].set_color(C_DISP)
        pair = VGroup(q1, q2).arrange(DOWN if PORTRAIT else RIGHT, buff=0.35 if PORTRAIT else 1.2)
        pair.next_to(self.hook[0], DOWN, buff=0.35)
        if PORTRAIT:
            pair.set_x(L["cx"])
        self.sfx("pop", -8)
        self.play(FadeIn(q1, shift=UP * 0.3), run_time=c.t(0.2 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(q2, shift=UP * 0.3), run_time=c.t(0.2 * f))
        self.play(Wiggle(q1[2]), Wiggle(q2[2]), run_time=c.left(0.7))
        self.hook.add(pair)

    def beat_trap(self, c):
        C, D = self.opts[2], self.opts[3]
        w1, w2 = self.phrase(C, "displacement"), self.phrase(D, "same")
        u1 = Underline(w1, color=C_ACC, stroke_width=5, buff=0.04)
        u2 = Underline(w2, color=C_ACC, stroke_width=5, buff=0.04)
        q1 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(C[0].get_right() + LEFT * 0.45)
        q2 = lat("?", 34, color=C_ACC, weight=BOLD).move_to(D[0].get_right() + LEFT * 0.45)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), w1.animate.set_color(C_ACC), Create(u1), run_time=c.t(0.15))
        self.play(FadeIn(q1, scale=0.4), Wiggle(w1), run_time=c.t(0.25))
        c.until(c.onset(1, 0.5))
        self.play(D[0].animate.set_stroke(C_ACC, width=5), w2.animate.set_color(C_ACC), Create(u2), run_time=c.t(0.15))
        self.play(FadeIn(q2, scale=0.4), Wiggle(w2), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("let's walk both paths", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    def beat_map1(self, c):
        self.build_map()
        self.play(FadeIn(self.school, shift=UP * 0.2), run_time=c.t(0.15))
        self.play(FadeIn(self.home, shift=UP * 0.2), run_time=c.t(0.15))
        c.until(c.onset(1, 0.45) - 0.1)
        self.play(GrowFromCenter(self.scale_lbl[0]), FadeIn(self.scale_lbl[1]), run_time=c.t(0.25))
        self.play(Indicate(self.scale_lbl[1]), run_time=c.left(0.6))

    def beat_map2(self, c):
        self.play(DrawBorderThenFill(self.hill[0]), FadeIn(self.hill[1]), run_time=c.t(0.3))
        c.until(c.onset(1, 0.45) - 0.1)
        self.play(Create(self.road_bg), run_time=c.left(0.7))

    def beat_walkA(self, c, quick=False):
        if quick:
            self.build_map()
            self.play(FadeIn(self.school), FadeIn(self.home), DrawBorderThenFill(self.hill[0]), FadeIn(self.hill[1]),
                      Create(self.road_bg), FadeIn(self.scale_lbl), run_time=c.t(0.15))
        self.add(self.wA)
        self.play(FadeIn(self.wA, scale=0.5), FadeIn(self.odoA), run_time=c.t(0.1))
        self.play(Create(self.path_A), self.tA.animate.set_value(1), run_time=c.t(0.5), rate_func=smooth)
        c.until(c.onset(1, 0.55) - 0.1)
        self.sfx("ding", -12)
        self.frozen(self.odoA[1], Indicate(self.odoA, color=C_A, scale_factor=1.15), run_time=c.left(0.6))

    def beat_walkB(self, c):
        self.add(self.wB)
        self.play(FadeIn(self.wB, scale=0.5), FadeIn(self.odoB), run_time=c.t(0.1))
        self.play(Create(self.path_B), self.tB.animate.set_value(1), run_time=c.t(0.55), rate_func=smooth)
        c.until(c.onset(1, 0.6) - 0.1)
        self.sfx("ding", -12)
        self.frozen(self.odoB[1], Indicate(self.odoB, color=C_B, scale_factor=1.15), run_time=c.left(0.6))

    def beat_distKey(self, c):
        cmp = MathTex(r"628\ \mathrm{m}", ">", r"400\ \mathrm{m}", font_size=54)
        cmp[0].set_color(C_B); cmp[2].set_color(C_A)
        cmp.move_to(CEN + UP * M["R"] * 0.62)
        bg = BackgroundRectangle(cmp, color=BG, fill_opacity=0.85, buff=0.12)
        self.play(self.path_B.animate.set_stroke(width=12), run_time=c.t(0.2), rate_func=there_and_back)
        c.until(c.onset(1, 0.45) - 0.1)
        self.play(FadeIn(bg), Write(cmp), run_time=c.t(0.25))
        self.play(Circumscribe(self.odoB, color=C_B), run_time=c.left(0.7))
        self.cmp = VGroup(bg, cmp)

    def beat_disp1(self, c):
        self.play(FadeOut(self.cmp), run_time=c.t(0.08))
        self.tB.set_value(0)
        self.wB.update()
        arr = self.disp_arrow(lambda: road_point(self.tB.get_value()))
        lbl = lat("displacement", M["font"], color=C_DISP, weight=BOLD)
        lbl.add_updater(lambda m: m.move_to(CEN + DOWN * 0.38))
        self.add(arr)
        self.play(FadeIn(lbl), run_time=c.t(0.1))
        self.frozen(self.odoB[1], Indicate(self.wB), run_time=c.t(0.08))
        self.odoB[1].suspend_updating()          # replay: odometer stays at 628 (we only watch the arrow)
        self.play(self.tB.animate.set_value(1), run_time=c.left(0.85), rate_func=smooth)
        self.odoB[1].resume_updating()
        self.disp_lbl, self.dispB = lbl, arr

    def beat_disp2(self, c, quick=False):
        if quick:   # TikTok: show the arrow appear directly
            self.disp_lbl = lat("displacement", M["font"], color=C_DISP, weight=BOLD).move_to(CEN + DOWN * 0.38)
            self.play(FadeIn(self.disp_lbl), run_time=c.t(0.08))
        a_arrow = Arrow(S_PT, H_PT, buff=0, color=C_DISP, stroke_width=10, max_tip_length_to_length_ratio=0.08).set_z_index(7)
        if hasattr(self, "dispB"):
            self.remove(self.dispB)
        self.add(a_arrow)
        self.play(GrowArrow(a_arrow), run_time=c.t(0.2))
        eq = MathTex(r"\vec{d}_A", "=", r"\vec{d}_B", "=", r"400\ \mathrm{m}\ \rightarrow", font_size=50)
        eq[0].set_color(C_A); eq[2].set_color(C_B); eq[4].set_color(C_DISP)
        eq.move_to(CEN + UP * M["R"] * (0.62 if not PORTRAIT else 0.55))
        if PORTRAIT:
            eq.scale(0.8)
        bg = BackgroundRectangle(eq, color=BG, fill_opacity=0.85, buff=0.12)
        c.until(c.onset(2, 0.45) - 0.1)
        self.sfx("sparkle", -10)
        self.play(FadeIn(bg), Write(eq), run_time=c.t(0.25))
        self.play(Flash(H_PT, color=C_DISP, line_length=0.3), Indicate(a_arrow, color=WHITE), run_time=c.left(0.7))
        self.disp_arrow_AB, self.eq_disp = a_arrow, VGroup(bg, eq)

    def beat_whatif1(self, c):
        self.play(FadeOut(self.eq_disp), FadeOut(self.disp_arrow_AB), FadeOut(self.wA), FadeOut(self.odoA),
                  self.path_A.animate.set_opacity(0.25), run_time=c.t(0.15))
        arr = self.disp_arrow(lambda: road_point(self.tB.get_value()))
        self.add(arr)
        back = Arc(radius=M["R"], start_angle=0, angle=PI, arc_center=CEN, color=C_ACC, stroke_width=5).set_z_index(5)
        c.until(c.onset(1, 0.3))
        self.play(Create(back), self.tB.animate.set_value(2), run_time=c.left(0.85), rate_func=smooth)
        self.back, self.arrB2 = back, arr

    def beat_whatif2(self, c):
        z = MathTex(r"\text{displacement} = 0", font_size=56, color=C_DISP)
        z.move_to(CEN + UP * M["R"] * 0.6)
        if PORTRAIT:
            z.scale(0.85)
        bg = BackgroundRectangle(z, color=BG, fill_opacity=0.85, buff=0.12)
        self.sfx("ding", -10)
        self.frozen(self.odoB[1], Circumscribe(self.odoB, color=C_B), run_time=c.t(0.3))
        c.until(c.onset(1, 0.5) - 0.1)
        self.sfx("sparkle", -10)
        self.play(FadeIn(bg), Write(z), Flash(S_PT, color=C_DISP), run_time=c.left(0.8))

    def key_body(self):
        f = 40 if not PORTRAIT else 34
        l1 = MathTex(r"\text{distance}", r"= \text{length of the path}", r"\;\;(\text{scalar})", font_size=f)
        l2 = MathTex(r"\text{displacement}", r"= \text{start} \rightarrow \text{end}", r"\;\;(\text{vector})", font_size=f)
        l2[0].set_color(C_DISP); l2[2].set_color(C_DISP)
        l3 = MathTex(r"\text{distance} \;\geq\; |\text{displacement}|", font_size=f + 2, color=C_ACC)
        if PORTRAIT:
            l1 = VGroup(MathTex(r"\text{distance}", font_size=f + 4), MathTex(r"= \text{path length (scalar)}", font_size=f)).arrange(DOWN, buff=0.1)
            l2 = VGroup(MathTex(r"\text{displacement}", font_size=f + 4, color=C_DISP),
                        MathTex(r"= \text{start} \rightarrow \text{end (vector)}", font_size=f, color=C_DISP)).arrange(DOWN, buff=0.1)
        return [l1, l2, l3]


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_q(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("true",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(c.onset(1, 0.3))
            n = len(self.q_stem)
            self.play(Write(self.q_stem[: max(1, n // 2)]), run_time=c.left(0.85))
        with self.cue("q2") as c:
            n = len(self.q_stem)
            self.play(Write(self.q_stem[max(1, n // 2):]), run_time=c.t(0.8))
        with self.cue("qtrue") as c:
            self.beat_highlight_word(c)
        for i, cid in enumerate(("optA", "optB", "optC", "optD")):
            with self.cue(cid) as c:
                self.beat_read_option(c, i)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("map1") as c:
            self.beat_map1(c)
        with self.cue("map2") as c:
            self.beat_map2(c)
        with self.cue("walkA") as c:
            self.beat_walkA(c)
        with self.cue("walkB") as c:
            self.beat_walkB(c)
        with self.cue("distKey") as c:
            self.beat_distKey(c)
        with self.cue("disp1") as c:
            self.beat_disp1(c)
        with self.cue("disp2") as c:
            self.beat_disp2(c)
        with self.cue("whatif1") as c:
            self.beat_whatif1(c)
        with self.cue("whatif2") as c:
            self.beat_whatif2(c)
        with self.cue("key") as c:
            self.clear(c.t(0.1))
            self.beat_card(c, "ቁልፍ ሃሳብ", self.key_body())
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            for k, i in enumerate((0, 2, 3)):
                c.until(c.onset(k, 0.1 + 0.22 * k))
                self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_BAD), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                am("“የት ደረሰ?”  →  displacement", 38, color=C_DISP, weight=BOLD),
                am("“ምን ያህል ሄደ?”  →  distance", 38, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook_q(c, f=0.45)
        self.build_question(Q, highlight=("true",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.55))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=c.left(0.7))
        with self.cue("tt_opts", subtitle=False) as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.05 + 0.23 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_walkA") as c:
            self.clear(0.3)
            self.beat_walkA(c, quick=True)
        with self.cue("tt_walkB") as c:
            self.beat_walkB(c)
        with self.cue("tt_disp") as c:
            self.beat_disp2(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 3", 60, weight=BOLD, color=C_ACCENT)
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
