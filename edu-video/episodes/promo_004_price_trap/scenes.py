"""Daily promo 4 — up 20%, then down 20%: back to 100 birr? (100 → 120 → 96)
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

C_UP = "#22C55E"
C_DOWN = "#EF4444"


def bar(h, color, label):
    b = Rectangle(width=1.3, height=h, fill_color=color, fill_opacity=0.85, stroke_color=WHITE, stroke_width=3)
    t = lat(label, 40, color=INK, weight=BOLD)
    return VGroup(b, t)


class TikTok(TikTokBase):
    HEAD = "SALE"
    EASY = "ወደ 100 ይመለሳል… 😎"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        steps = VGroup(lat("100 ብር", 54, color=INK, weight=BOLD), lat("+20%", 54, color=C_UP, weight=BOLD),
                       lat("−20%", 54, color=C_DOWN, weight=BOLD), lat("= ?", 64, color=C_ACC, weight=BOLD)
                       ).arrange(DOWN, buff=0.35).move_to(UP * 3.2 + RIGHT * CX)
        for m in steps:
            self.sfx("pop", -12)
            self.play(FadeIn(m, shift=UP * 0.2), run_time=c.t(0.12))
        self.play(Indicate(steps[-1], color=C_ACC, scale_factor=1.2), run_time=c.left(0.6))
        self.steps = steps

    def beat_wrong(self, c):
        self.wrong_g = self.show_wrong(c, "= 100 ብር?", DOWN * 0.6 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.steps, self.wrong_g, rt=c.t(0.06))
        base = DOWN * 0.4
        k = 0.03
        b1 = Rectangle(width=1.3, height=100 * k, fill_color=C_ACCENT, fill_opacity=0.85, stroke_color=WHITE, stroke_width=3)
        b2 = Rectangle(width=1.3, height=120 * k, fill_color=C_UP, fill_opacity=0.85, stroke_color=WHITE, stroke_width=3)
        b3 = Rectangle(width=1.3, height=96 * k, fill_color=C_DOWN, fill_opacity=0.85, stroke_color=WHITE, stroke_width=3)
        for b, dx in ((b1, -2.1), (b2, 0), (b3, 2.1)):
            b.move_to(base + RIGHT * (CX + dx), aligned_edge=DOWN)
        l1 = lat("100", 40, color=INK, weight=BOLD).next_to(b1, UP, buff=0.15)
        l2 = lat("120", 40, color=C_UP, weight=BOLD).next_to(b2, UP, buff=0.15)
        l3 = lat("96", 48, color=C_DOWN, weight=BOLD).next_to(b3, UP, buff=0.15)
        n2 = lat("+20", 32, color=C_UP).next_to(VGroup(b1, b2), DOWN, buff=0.25)
        n3 = lat("−24", 32, color=C_DOWN).next_to(VGroup(b2, b3), DOWN, buff=0.25)
        self.play(GrowFromEdge(b1, DOWN), FadeIn(l1), run_time=c.t(0.12))
        self.sfx("pop", -12)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), FadeIn(n2), run_time=c.t(0.2))
        self.sfx("pop", -12)
        self.play(GrowFromEdge(b3, DOWN), FadeIn(l3), FadeIn(n3), run_time=c.t(0.25))
        self.finish_see(c, "96 ብር ✅", DOWN * 2.6 + RIGHT * CX)
