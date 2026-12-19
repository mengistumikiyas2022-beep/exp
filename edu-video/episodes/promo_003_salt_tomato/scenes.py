"""Daily promo 3 — salt on a tomato salad: where does the water come from? (osmosis, ties to Biology Q4)
Render (portrait only): ASPECT=9:16 manim -r 1080,1920 --fps 30 --media_dir media scenes.py TikTok
"""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("promo1_scenes", HERE.parent / "promo_001_see_it" / "scenes.py")
P1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P1)

CX = L["cx"]


class Base(P1.Promo):
    EPISODE = HERE
    EASY = "ቀላል ነው… 😎"
    OOPS = "ብዙዎች ይሳሳታሉ!"
    HEAD = "EVERYDAY"

    def beat_hook(self, c):
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.3, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(UP * 2.6 + RIGHT * CX)
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.2)
        easy = am(self.EASY, 40, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(card, shift=UP * 0.8), FadeIn(head), FadeIn(easy), run_time=c.t(0.18))
        c.until(c.dur * 0.55)
        oops = am(self.OOPS, 40, color=C_BAD, weight=BOLD).move_to(easy)
        self.sfx("boing", -10)
        self.play(Transform(easy, oops), Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU), run_time=c.t(0.2))
        self.play(Indicate(easy, color=C_BAD), run_time=c.left(0.6))
        self.card = VGroup(card, head, easy)

    def show_wrong(self, c, text, anchor):
        """The common slip, crossed out."""
        slip = am(text, 40, color=C_BAD, weight=BOLD).move_to(anchor)
        fit(slip, 6.4)
        self.play(FadeIn(slip, shift=UP * 0.2), run_time=c.t(0.15))
        c.until(c.dur * 0.55)
        cross = x_mark(r=0.38).next_to(slip, RIGHT, buff=0.2)
        if cross.get_right()[0] > CX + 3.6:
            cross.next_to(slip, DOWN, buff=0.2)
        self.sfx("wrong", -10)
        self.play(Create(cross), Indicate(slip, color=C_BAD), run_time=c.left(0.6))
        return VGroup(slip, cross)

    def finish_see(self, c, text, anchor):
        ans = am(text, 46, color=C_GOOD, weight=BOLD).move_to(anchor)
        fit(ans, 6.4)
        ok = check_mark(r=0.38).next_to(ans, DOWN, buff=0.25)
        self.sfx("ding", -8)
        self.play(Write(ans), Create(ok), run_time=c.t(0.12))
        self.play(Indicate(ans, color=C_GOOD, scale_factor=1.1), run_time=c.left(0.6))
        self.keep = Group(*[m for m in self.mobjects if m is not self._sub])


class TikTokBase(Base):
    def construct(self):
        for cue, beat in [("hook", self.beat_hook), ("ask", self.beat_ask), ("wrong", self.beat_wrong),
                          ("see", self.beat_see), ("brand", self.beat_brand_promo), ("subjects", self.beat_subjects),
                          ("family", self.beat_family), ("cta", self.beat_cta)]:
            with self.cue(cue) as c:
                beat(c)
        self.wait(0.6)

C_TOM = "#EF4444"
C_WATER = "#38BDF8"
C_SALT = "#F8FAFC"


class TikTok(TikTokBase):
    HEAD = "SALAD"
    EASY = "ጨው ጨመርን… 🧂"
    OOPS = "ውሃ ወጣ! 💧"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        plate = Ellipse(width=5.6, height=1.6, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0).move_to(UP * 3.6 + RIGHT * CX)
        slices = VGroup(*[Circle(radius=0.55, fill_color=C_TOM, fill_opacity=1, stroke_color="#B91C1C", stroke_width=4)
                          .move_to(plate.get_center() + RIGHT * (i - 1.5) * 1.15 + UP * 0.2) for i in range(4)])
        self.play(FadeIn(plate), LaggedStart(*[FadeIn(s, scale=0.6) for s in slices], lag_ratio=0.2), run_time=c.t(0.2))
        salt = VGroup(*[Dot(radius=0.05, color=C_SALT).move_to(plate.get_center() + RIGHT * np.random.uniform(-2.2, 2.2) + UP * np.random.uniform(0.6, 1.8)) for _ in range(30)])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[d.animate.shift(DOWN * 1.2) for d in salt], lag_ratio=0.03), FadeIn(salt), run_time=c.t(0.2))
        puddle = Ellipse(width=4.6, height=0.6, fill_color=C_WATER, fill_opacity=0.55, stroke_width=0).move_to(plate.get_center() + DOWN * 0.35)
        q = am("💧 ከየት መጣ?", 56, color=C_ACC, weight=BOLD).move_to(UP * 1.4 + RIGHT * CX)
        self.play(FadeIn(puddle), FadeIn(q, scale=0.6), run_time=c.t(0.2))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g = VGroup(plate, slices, salt, puddle)
        self.q = q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ከጨው ነው? ጨው ደረቅ ነው!", UP * 1.4 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.06))
        cen = UP * 2.9 + RIGHT * CX
        cell = RoundedRectangle(corner_radius=0.5, width=3.2, height=2.6, stroke_color="#22C55E", stroke_width=6,
                                fill_color=C_TOM, fill_opacity=0.25).move_to(cen + LEFT * 1.4)
        lab = lat("cell", 30, color="#22C55E", weight=BOLD).next_to(cell, UP, buff=0.15)
        water = VGroup(*[Dot(radius=0.09, color=C_WATER).move_to(cell.get_center() + RIGHT * np.random.uniform(-1.2, 1.2) + UP * np.random.uniform(-0.9, 0.9)) for _ in range(18)])
        salt = VGroup(*[Square(side_length=0.16, fill_color=C_SALT, fill_opacity=1, stroke_width=0).move_to(cen + RIGHT * np.random.uniform(1.0, 3.0) + UP * np.random.uniform(-1.1, 1.1)) for _ in range(14)])
        sl = am("ጨው 🧂", 30, color=C_SALT, weight=BOLD).next_to(salt, UP, buff=0.2)
        self.play(FadeIn(cell), FadeIn(lab), FadeIn(water), FadeIn(salt), FadeIn(sl), run_time=c.t(0.15))
        movers = water[:11]
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[d.animate.move_to(cen + RIGHT * np.random.uniform(1.1, 2.9) + UP * np.random.uniform(-1.0, 1.0)) for d in movers], lag_ratio=0.08),
                  cell.animate.stretch(0.82, 0), run_time=c.t(0.3))
        arr = Arrow(cell.get_right() + LEFT * 0.2, cen + RIGHT * 1.6, color=C_WATER, buff=0.05, stroke_width=8)
        self.play(GrowArrow(arr), run_time=c.t(0.08))
        self.finish_see(c, "Osmosis 💧→🧂", DOWN * 0.3 + RIGHT * CX)
