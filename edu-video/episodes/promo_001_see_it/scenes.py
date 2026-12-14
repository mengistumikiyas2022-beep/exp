"""Daily promo 1 — "memorizing fades, understanding stays" (vertical Shorts/TikTok, about 40 s).

Arc: playful real-life hook (all-night memorizing, then the exam twists the question) → memorized notes blow
away, the understood idea lights up and stays → brand → a 10-second live demo of what our lessons do (ball at the
top of its flight: v = 0 but a = g, the classic trap, *shown*) → every subject, a new question every day →
send it to the student in your family → subscribe.

Physics check: a ball thrown straight up decelerates at g = 9.8 m/s² on the way up, has v = 0 for an instant at the
top, and still accelerates downward at 9.8 m/s² there and on the way down. Nothing in the copy claims numbers
about the channel or its viewers.
Render (portrait only): ASPECT=9:16 manim -r 1080,1920 --fps 30 --media_dir media scenes.py TikTok
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
CX = L["cx"]
C_PAGE = "#E2E8F0"
C_NIGHT = "#1E293B"

_vs.SUB_COLOURS += [(r"ማትሪክ በዓይን", C_ACCENT), (r"\b0\b", C_BAD)]


def page(w=2.2, h=2.8, color=C_PAGE):
    """A sheet of notes: paper with scribbled lines."""
    sheet = RoundedRectangle(corner_radius=0.08, width=w, height=h, fill_color=color, fill_opacity=1,
                             stroke_color="#94A3B8", stroke_width=2)
    lines = VGroup(*[Line(LEFT * (w / 2 - 0.25), RIGHT * (w / 2 - 0.25 - (0.5 if i % 3 == 2 else 0.0)),
                          color="#64748B", stroke_width=3) for i in range(7)]).arrange(DOWN, buff=0.26)
    lines.move_to(sheet).align_to(sheet, LEFT).shift(RIGHT * 0.25)
    return VGroup(sheet, lines)


def clock(r=0.75):
    face = Circle(radius=r, color=INK, stroke_width=5, fill_color=C_NIGHT, fill_opacity=1)
    ticks = VGroup(*[Line(UP * (r - 0.12), UP * (r - 0.02), color=DIM, stroke_width=3).rotate(i * TAU / 12, about_point=ORIGIN)
                     for i in range(12)])
    hour = Line(ORIGIN, UP * r * 0.5, color=INK, stroke_width=6)
    minute = Line(ORIGIN, UP * r * 0.78, color=C_ACC, stroke_width=4)
    return VGroup(face, ticks, hour, minute, Dot(radius=0.05, color=INK))


def bulb(r=0.7):
    glass = Circle(radius=r, color=C_ACC, stroke_width=5, fill_color=C_ACC, fill_opacity=0.0)
    base = VGroup(*[RoundedRectangle(corner_radius=0.05, width=r * 0.9 - i * 0.08, height=0.16, color=DIM,
                                     fill_color=DIM, fill_opacity=1, stroke_width=0) for i in range(3)]
                  ).arrange(DOWN, buff=0.04).next_to(glass, DOWN, buff=-0.08)
    fil = VMobject(color=C_ACC, stroke_width=4).set_points_smoothly(
        [glass.get_center() + v for v in (LEFT * 0.22 + DOWN * 0.2, LEFT * 0.1 + UP * 0.15, ORIGIN,
                                          RIGHT * 0.1 + UP * 0.15, RIGHT * 0.22 + DOWN * 0.2)])
    rays = VGroup(*[Line(UP * (r + 0.2), UP * (r + 0.55), color=C_ACC, stroke_width=6)
                    .rotate(a, about_point=ORIGIN).shift(glass.get_center())
                    for a in np.linspace(-1.2, 1.2, 7)])
    return VGroup(glass, base, fil, rays)


def person(color, label):
    head = Circle(radius=0.32, color=color, fill_color=color, fill_opacity=1, stroke_width=0)
    body = ArcBetweenPoints(LEFT * 0.55, RIGHT * 0.55, angle=-PI, color=color, stroke_width=0)
    body = VGroup(body, Line(LEFT * 0.55, RIGHT * 0.55)).set_fill(color, 1).set_stroke(width=0)
    body = Sector(radius=0.58, angle=PI, start_angle=0, fill_color=color, fill_opacity=1, stroke_width=0)
    fig = VGroup(head, body.next_to(head, DOWN, buff=0.08))
    return VGroup(fig, am(label, 30, color=INK)).arrange(DOWN, buff=0.18)


def phone():
    body = RoundedRectangle(corner_radius=0.3, width=2.0, height=3.4, color=INK, stroke_width=5,
                            fill_color=C_PANEL, fill_opacity=1)
    play = Triangle(fill_color=C_BAD, fill_opacity=1, stroke_width=0).scale(0.35).rotate(-PI / 2)
    screen = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.0, fill_color="#0B0F15", fill_opacity=1,
                              stroke_width=0).shift(UP * 0.5)
    tag = am("ማትሪክ በዓይን", 22, color=C_ACCENT, weight=BOLD).next_to(screen, DOWN, buff=0.25)
    return VGroup(body, screen, play.move_to(screen), tag)


class Promo(QAScene):
    EPISODE = HERE
    TIMELINE = "tiktok"
    BADGE = "EUEE · ESSLCE prep"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE"

    # ---------------------------------------------------------------- 1. all night, then the twist
    def beat_hook(self, c):
        clk = clock().move_to(UP * 4.3 + RIGHT * (CX + 1.9))
        night = lat("03:00", 30, color=DIM, weight=BOLD).next_to(clk, LEFT, buff=0.3)
        pages = VGroup(*[page().rotate(a).shift(RIGHT * dx + UP * dy)
                         for a, dx, dy in ((0.12, -0.25, 0.0), (-0.08, 0.15, 0.12), (0.05, -0.05, 0.24),
                                           (-0.14, 0.2, 0.36), (0.09, -0.15, 0.48))]).move_to(UP * 2.3 + RIGHT * CX)
        self.sfx("tick", -14)
        self.play(FadeIn(clk, scale=0.8), FadeIn(night), run_time=c.t(0.06))
        hands = VGroup(clk[2], clk[3])
        stack = []
        for i, p in enumerate(pages):
            self.sfx("pop", -16)
            stack.append(p)
            self.play(FadeIn(p, shift=DOWN * 0.5, scale=1.1),
                      Rotate(clk[3], -TAU * 0.9, about_point=clk[0].get_center()),
                      Rotate(clk[2], -TAU / 14, about_point=clk[0].get_center()),
                      run_time=min(0.4, c.t(0.06)))
        self.pages, self.clk, self.night = pages, clk, night
        c.until(c.onset(1, 0.45) - 0.05)
        # the exam card slides in; the question it shows is not the one that was memorized
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.3, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(DOWN * 0.95 + RIGHT * CX)
        head = lat("EXAM", 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.2)
        memo = am("ሸምድጄዋለሁ ✓", 34, color=C_GOOD).move_to(card).shift(DOWN * 0.15)
        twist = am("ጥያቄው ተቀየረ!", 40, color=C_BAD, weight=BOLD).move_to(memo)
        q = am("?", 120, color=C_BAD, weight=BOLD).next_to(card, RIGHT, buff=-0.6).shift(UP * 1.2)
        self.sfx("whoosh", -10)
        self.play(FadeIn(card, shift=UP * 0.8), FadeIn(head), FadeIn(memo), run_time=c.t(0.1))
        self.sfx("boing", -10)
        self.play(Transform(memo, twist), Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU),
                  run_time=c.t(0.12))
        self.play(FadeIn(q, scale=0.3), pages.animate.set_opacity(0.55), run_time=c.left(0.5))
        self.card = VGroup(card, head, memo, q)

    # ---------------------------------------------------------------- 2. memorized fades, understood stays
    def beat_forget(self, c):
        self.drop(self.card, rt=c.t(0.06))
        rng = np.random.default_rng(3)
        self.sfx("whoosh", -9)
        self.play(*[p.animate.shift(np.array([rng.uniform(-4, 4), rng.uniform(1.5, 4), 0])).rotate(rng.uniform(-2, 2))
                    .set_opacity(0) for p in self.pages],
                  FadeOut(self.clk), FadeOut(self.night), run_time=c.t(0.3))
        self.remove(self.pages)
        lbl = am("ሸምደዳ", 40, color=DIM).move_to(UP * 3.9 + RIGHT * CX)
        strike = Line(lbl.get_left(), lbl.get_right(), color=C_BAD, stroke_width=6)
        self.play(FadeIn(lbl), Create(strike), run_time=c.t(0.1))
        c.until(c.onset(1, 0.5) - 0.05)
        b = bulb().move_to(UP * 1.3 + RIGHT * CX)
        got = am("ገባኝ!", 56, color=C_ACC, weight=BOLD).next_to(b, DOWN, buff=0.45)
        self.play(FadeIn(b[0]), FadeIn(b[1]), Create(b[2]), run_time=c.t(0.1))
        self.sfx("ding", -8)
        self.play(b[0].animate.set_fill(C_ACC, opacity=0.35), LaggedStart(*[Create(r) for r in b[3]], lag_ratio=0.1),
                  Write(got), run_time=c.t(0.18))
        self.play(Indicate(got, color=C_ACC, scale_factor=1.15), run_time=c.left(0.7))
        self.keep = VGroup(lbl, strike, b, got)

    # ---------------------------------------------------------------- 3. brand
    def beat_brand_promo(self, c):
        self.drop(self.keep, rt=c.t(0.05))
        brand = self.build_brand().move_to(UP * 1.6 + RIGHT * CX)
        series = self.badge(self.BADGE, size=26).next_to(brand, DOWN, buff=0.55)
        self.sfx("sparkle", -12)
        self.play(DrawBorderThenFill(brand[0]), Write(brand[1][0]), run_time=c.t(0.3))
        self.play(FadeIn(brand[1][1], shift=UP * 0.2), FadeIn(series, shift=UP * 0.2), run_time=c.t(0.15))
        c.until(c.onset(2, 0.6))
        self.play(Indicate(brand[0], color=C_ACC, scale_factor=1.12), run_time=c.left(0.6))
        self.brand_g = VGroup(brand, series)

    # ---------------------------------------------------------------- 4–5. the demo: v = 0 at the top, a = g
    def build_demo(self):
        x = CX - 1.0
        self.y0, self.y1 = -1.6, 3.9
        ground = Line(LEFT * 3.0, RIGHT * 2.6, color=DIM, stroke_width=4).move_to(UP * (self.y0 - 0.32) + RIGHT * CX)
        path = DashedLine(UP * self.y0, UP * self.y1, color=DIM, stroke_width=2, dash_length=0.12).shift(RIGHT * x)
        self.h = ValueTracker(0.0)    # 0 → 1: fraction of the max height
        self.vel = ValueTracker(1.0)  # signed velocity, as a fraction of the launch speed
        ball = always_redraw(lambda: Circle(radius=0.28, fill_color=INK, fill_opacity=1, stroke_width=0)
                             .move_to(RIGHT * x + UP * (self.y0 + (self.y1 - self.y0) * self.h.get_value())))
        self.ball_x = x

        def varrow():
            v = self.vel.get_value()
            p = ball.get_center() + LEFT * 0.42   # left of the ball, so it never hides the yellow g arrow
            if abs(v) < 0.03:
                return VGroup()
            return Arrow(p, p + UP * 1.9 * v, buff=0.3, color=C_VEL, stroke_width=9, max_tip_length_to_length_ratio=0.3)
        vec = always_redraw(varrow)
        v_txt = lat("v =", 34, color=C_VEL, weight=BOLD)
        v_unit = lat("m/s", 26, color=C_VEL)
        v_row = VGroup(v_txt, lat("14.0", 40, color=C_VEL, weight=BOLD), v_unit).arrange(RIGHT, buff=0.15)
        v_row.move_to(UP * 2.6 + RIGHT * (CX + 1.65))
        slot = v_row[1].get_left()   # no LaTeX here: the number is plain text, redrawn each frame
        v_num = always_redraw(lambda: lat(f"{14.0 * abs(self.vel.get_value()):.1f}", 40, color=C_VEL, weight=BOLD)
                              .move_to(slot, LEFT))
        v_row[1].set_opacity(0)
        v_row.add(v_num)
        self.add(ground, path)
        self.demo = VGroup(ground, path, ball, vec, v_row)
        self.ball, self.vec, self.v_row = ball, vec, v_row
        return self.demo

    def beat_demo_q(self, c):
        self.drop(self.brand_g, rt=c.t(0.05))
        g = self.build_demo()
        self.play(FadeIn(g[0]), Create(g[1]), FadeIn(self.ball), FadeIn(self.v_row), run_time=c.t(0.08))
        self.add(self.vec)
        self.sfx("whoosh", -12)
        # rising: h = 1 - (1 - s)^2, v = 1 - s (uniform deceleration)
        s = ValueTracker(0.0)
        self.h.add_updater(lambda m: m.set_value(1 - (1 - s.get_value()) ** 2))
        self.vel.add_updater(lambda m: m.set_value(1 - s.get_value()))
        self.add(self.h, self.vel)
        c.until(c.onset(1, 0.3) - 0.1)
        self.play(s.animate.set_value(1.0), rate_func=linear, run_time=c.run_until(c.onset(2, 0.62)))
        self.h.clear_updaters(); self.vel.clear_updaters()
        self.h.set_value(1.0); self.vel.set_value(0.0)
        self.sfx("tick", -10)
        top = SurroundingRectangle(self.v_row, color=C_VEL, buff=0.15, corner_radius=0.1)
        a_q = VGroup(lat("a =", 34, color=C_ACC, weight=BOLD), am("?", 52, color=C_ACC, weight=BOLD)
                     ).arrange(RIGHT, buff=0.18).next_to(self.v_row, DOWN, buff=0.55).align_to(self.v_row, LEFT)
        self.play(Create(top), run_time=0.3)
        self.play(FadeIn(a_q, scale=0.6), run_time=c.left(0.5))
        self.top_box, self.a_q = top, a_q

    def beat_demo_a(self, c):
        zero = VGroup(lat("a = 0", 40, color=C_BAD, weight=BOLD)).move_to(self.a_q, LEFT).align_to(self.a_q, LEFT)
        self.play(FadeOut(self.top_box), Transform(self.a_q, zero), run_time=c.t(0.08))
        cross = x_mark(r=0.32).next_to(zero, RIGHT, buff=0.3)
        c.until(c.onset(1, 0.3) - 0.15)
        self.sfx("wrong", -10)
        self.play(Create(cross), run_time=0.35)
        # gravity arrow stays the same, top and on the way down
        garrow = always_redraw(lambda: Arrow(self.ball.get_center() + RIGHT * 0.42, self.ball.get_center() + RIGHT * 0.42 + DOWN * 1.5, buff=0.3,
                                             color=C_ACC, stroke_width=10, max_tip_length_to_length_ratio=0.3))
        glabel = always_redraw(lambda: lat("g", 38, color=C_ACC, weight=BOLD)
                               .next_to(self.ball.get_center() + RIGHT * 0.42 + DOWN * 1.1, RIGHT, buff=0.25))
        right = VGroup(lat("a = 9.8", 40, color=C_ACC, weight=BOLD), lat("m/s²  ↓", 28, color=C_ACC)
                       ).arrange(RIGHT, buff=0.15).move_to(zero, LEFT).align_to(zero, LEFT)
        self.sfx("pop", -10)
        self.play(GrowArrow(garrow), FadeIn(glabel), run_time=c.t(0.12))
        self.add(garrow, glabel)
        self.play(FadeOut(VGroup(self.a_q, cross)), FadeIn(right, shift=LEFT * 0.3), run_time=c.t(0.1))
        # falling: v grows downward, the yellow arrow never changes
        s = ValueTracker(0.0)
        self.h.add_updater(lambda m: m.set_value(1 - s.get_value() ** 2))
        self.vel.add_updater(lambda m: m.set_value(-s.get_value()))
        self.add(self.h, self.vel)
        self.play(s.animate.set_value(1.0), rate_func=linear, run_time=c.left(0.7))
        self.h.clear_updaters(); self.vel.clear_updaters()
        ok = check_mark(r=0.32).next_to(right, DOWN, buff=0.3)
        self.sfx("ding", -10)
        self.play(Create(ok), Indicate(right, color=C_ACC), run_time=max(0.3, c.left(0.9)))
        self.demo_all = VGroup(self.demo, garrow, glabel, right, ok)
        self.remove(self.h, self.vel)   # trackers can't be faded by clear()
        for m in (self.ball, self.vec, garrow, glabel, self.v_row):
            for x in m.get_family():
                x.clear_updaters()

    # ---------------------------------------------------------------- 6. every subject, every day
    def beat_subjects(self, c):
        for m in list(self.mobjects):   # drop anything holding an empty arrow (the demo's redraws), then fade the rest
            if any(isinstance(x, Arrow) and not x.has_points() for x in m.get_family()):
                print("[promo] removing", type(m).__name__, flush=True)
                self.remove(m)
        self.clear(c.t(0.04))
        names = [("ፊዚክስ", C_VX), ("ኬሚስትሪ", "#FB7185"), ("ባዮሎጂ", C_GOOD), ("ሒሳብ", C_ACC), ("English", C_ACCENT),
                 ("SAT", "#F97316"), ("ኢኮኖሚክስ", "#2DD4BF"), ("ጂኦግራፊ", "#84CC16"), ("ታሪክ", "#E879F9")]
        chips = VGroup()
        for n, col in names:
            t = am(n, 30, color=BG, weight=BOLD)
            chips.add(VGroup(RoundedRectangle(corner_radius=0.22, width=2.05, height=0.9, fill_color=col,
                                              fill_opacity=1, stroke_width=0), t))
        for ch in chips:
            ch[1].move_to(ch[0])
            if ch[1].width > 1.8:
                ch[1].scale_to_fit_width(1.8)
        chips.arrange_in_grid(rows=3, cols=3, buff=(0.15, 0.3)).move_to(UP * 2.6 + RIGHT * CX)
        for i, ch in enumerate(chips):
            if i < 5:
                c.until(c.onset(i, 0.06 + 0.12 * i) - 0.05)
            self.sfx("pop", -15)
            self.play(FadeIn(ch, scale=0.4), run_time=0.22 if i < 5 else 0.12)
        c.until(c.onset(6, 0.72) - 0.1)
        cal = VGroup(RoundedRectangle(corner_radius=0.15, width=2.4, height=2.0, fill_color=INK, fill_opacity=1,
                                      stroke_width=0),
                     Rectangle(width=2.4, height=0.55, fill_color=C_BAD, fill_opacity=1, stroke_width=0))
        cal[1].align_to(cal[0], UP)
        day = ValueTracker(1)
        num = always_redraw(lambda: lat(str(int(day.get_value())), 64, color=BG, weight=BOLD)
                            .move_to(cal[0].get_center() + DOWN * 0.25))
        daily = am("በየቀኑ አዲስ ጥያቄ", 40, color=C_ACC, weight=BOLD)
        g = VGroup(cal, daily).arrange(RIGHT, buff=0.4).next_to(chips, DOWN, buff=0.8)
        if g.width > 6.6:
            g.scale_to_fit_width(6.6)
        g.set_x(CX)
        num.update()
        self.play(FadeIn(cal, shift=UP * 0.3), FadeIn(num), Write(daily), run_time=c.t(0.12))
        self.add(num)
        self.play(day.animate.set_value(7), rate_func=linear, run_time=c.left(0.85))

    # ---------------------------------------------------------------- 7. send it to the student at home
    def beat_family(self, c):
        self.clear(c.t(0.05))
        ph = phone().scale(0.9).move_to(UP * 3.0 + RIGHT * CX)
        people = VGroup(person(C_VX, "ልጅ"), person("#FB7185", "እህት"), person(C_GOOD, "ወንድም")
                        ).arrange(RIGHT, buff=0.75).move_to(DOWN * 0.6 + RIGHT * CX)
        self.play(FadeIn(ph, shift=UP * 0.3), run_time=c.t(0.1))
        for i, p in enumerate(people):
            c.until(c.onset(i + 1, 0.2 + 0.15 * i) - 0.05)
            self.play(FadeIn(p, shift=UP * 0.3), run_time=0.3)
        c.until(c.onset(4, 0.7) - 0.1)
        self.sfx("whoosh", -10)
        arrows = VGroup(*[CurvedArrow(ph.get_bottom() + DOWN * 0.1, p[0][0].get_top() + UP * 0.15,
                                      angle=a, color=C_ACC, stroke_width=6)
                          for p, a in zip(people, (0.5, 0.0001, -0.5))])
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.2), run_time=c.t(0.18))
        self.sfx("ding", -12)
        self.play(*[Indicate(p[0], color=C_ACC, scale_factor=1.15) for p in people], run_time=c.left(0.8))

    # ---------------------------------------------------------------- 8. subscribe
    def beat_cta(self, c):
        self.clear(c.t(0.06))
        brand = self.build_brand().move_to(UP * 2.9 + RIGHT * CX)
        icons = self.cta_icons()
        lab = icons[1][1]
        icons[1].remove(lab)
        icons[1].add(lat("subscribe", 22, color=DIM).next_to(icons[1][0], DOWN, buff=0.25))
        icons.next_to(brand, DOWN, buff=0.9).set_x(CX)
        self.play(FadeIn(brand, scale=0.9), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(i, scale=0.5, shift=UP * 0.2) for i in icons], lag_ratio=0.25),
                  run_time=c.t(0.3))
        self.play(Indicate(icons[1], color=C_BAD, scale_factor=1.2), run_time=c.left(0.7))


class TikTok(Promo):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("forget") as c:
            self.beat_forget(c)
        with self.cue("brand") as c:
            self.beat_brand_promo(c)
        with self.cue("demo_q") as c:
            self.beat_demo_q(c)
        with self.cue("demo_a") as c:
            self.beat_demo_a(c)
        with self.cue("subjects") as c:
            self.beat_subjects(c)
        with self.cue("family") as c:
            self.beat_family(c)
        with self.cue("cta") as c:
            self.beat_cta(c)
        self.wait(0.6)
