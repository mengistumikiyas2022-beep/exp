"""Daily promo 7 — why a long spanner loosens a tight nut: turning effect = force x distance (torque)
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

C_W = "#94A3B8"
C_F = "#F97316"


def spanner(length):
    nut = RegularPolygon(6, radius=0.35, fill_color="#64748B", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    arm = RoundedRectangle(corner_radius=0.1, width=length, height=0.32, fill_color=C_W, fill_opacity=1, stroke_width=0)
    arm.next_to(nut, RIGHT, buff=-0.1)
    return VGroup(arm, nut)


class TikTok(TikTokBase):
    HEAD = "GARAGE"
    EASY = "ጠበቀ… 😤"
    OOPS = "አልፈታ አለ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        a = spanner(2.0).move_to(UP * 4.0 + RIGHT * (CX - 1.2))
        b = spanner(4.0).move_to(UP * 2.4 + RIGHT * (CX - 0.2))
        la = am("አጭር 😩", 34, color=INK, weight=BOLD).next_to(a, RIGHT, buff=0.3)
        lb = am("ረጅም 😎", 34, color=C_GOOD, weight=BOLD).next_to(b, DOWN, buff=0.25)
        self.play(FadeIn(a), FadeIn(la), run_time=c.t(0.15))
        self.play(FadeIn(b), FadeIn(lb), run_time=c.t(0.15))
        q = am("ለምን? 🤔", 56, color=C_ACC, weight=BOLD).move_to(UP * 0.7 + RIGHT * CX)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(a, b, la, lb), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ጠንካራ ስለሆነ? አይደለም!", UP * 0.7 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.06))
        a = spanner(2.0).move_to(UP * 4.0 + RIGHT * (CX - 1.2))
        b = spanner(4.0).move_to(UP * 1.9 + RIGHT * (CX - 0.2))
        fa = Arrow(a[0].get_right() + UP * 1.6, a[0].get_right(), buff=0, color=C_F, stroke_width=10)
        fb = Arrow(b[0].get_right() + UP * 0.8, b[0].get_right(), buff=0, color=C_F, stroke_width=10)
        ta = lat("F × d", 36, color=INK, weight=BOLD).next_to(fa, LEFT, buff=0.2)
        tb = lat("½F × 2d", 36, color=C_GOOD, weight=BOLD).next_to(fb, LEFT, buff=0.2)
        self.play(FadeIn(a), FadeIn(b), run_time=c.t(0.1))
        self.sfx("pop", -12)
        self.play(GrowArrow(fa), FadeIn(ta), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(GrowArrow(fb), FadeIn(tb), run_time=c.t(0.15))
        eq = lat("F × d  =  ½F × 2d", 44, color=C_ACC, weight=BOLD).move_to(UP * 0.4 + RIGHT * CX)
        self.play(Write(eq), run_time=c.t(0.12))
        self.finish_see(c, "ርቀት × 2 → ኃይል ÷ 2", DOWN * 1.2 + RIGHT * CX)
