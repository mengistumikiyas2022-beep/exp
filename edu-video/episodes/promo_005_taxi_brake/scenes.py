"""Daily promo 5 — the taxi brakes, we lurch forward: nobody pushed us (inertia, Newton's first law)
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

C_BUS = "#2563EB"
C_P = "#F59E0B"


def taxi():
    body = RoundedRectangle(corner_radius=0.25, width=4.4, height=1.7, fill_color=C_BUS, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    win = Rectangle(width=3.6, height=0.6, fill_color="#BFDBFE", fill_opacity=1, stroke_width=0).move_to(body).shift(UP * 0.3)
    w1 = Circle(radius=0.32, fill_color="#111827", fill_opacity=1, stroke_color=WHITE, stroke_width=3).move_to(body.get_bottom() + LEFT * 1.3)
    w2 = w1.copy().move_to(body.get_bottom() + RIGHT * 1.3)
    return VGroup(body, win, w1, w2)


def person():
    head = Circle(radius=0.17, fill_color=C_P, fill_opacity=1, stroke_width=0)
    torso = Line(ORIGIN, DOWN * 0.55, color=C_P, stroke_width=10).next_to(head, DOWN, buff=0)
    return VGroup(head, torso)


class TikTok(TikTokBase):
    HEAD = "TAXI"
    EASY = "ታክሲው ቆመ…"
    OOPS = "ወደ ፊት ወደቅን! 😵"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        t = taxi().move_to(UP * 3.4 + RIGHT * (CX - 1.0))
        p = person().move_to(t[1].get_center() + DOWN * 0.1)
        self.play(FadeIn(t), FadeIn(p), run_time=c.t(0.12))
        self.play(VGroup(t, p).animate.shift(RIGHT * 1.0), run_time=c.t(0.2), rate_func=linear)
        q = am("ማን ገፋን? 🤔", 56, color=C_ACC, weight=BOLD).move_to(UP * 1.3 + RIGHT * CX)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.t, self.p, self.q = t, p, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ታክሲው ገፋን? አይደለም!", UP * 1.3 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.wrong_g, rt=c.t(0.06))
        v = Arrow(self.p.get_center(), self.p.get_center() + RIGHT * 1.2, color=C_P, buff=0, stroke_width=8)
        self.play(GrowArrow(v), run_time=c.t(0.1))
        stop = am("STOP 🛑", 40, color=C_BAD, weight=BOLD).next_to(self.t, UP, buff=0.2)
        self.sfx("boing", -10)
        self.play(FadeIn(stop), run_time=c.t(0.08))
        self.play(self.p.animate.shift(RIGHT * 1.3).rotate(-0.5), v.animate.shift(RIGHT * 1.3), run_time=c.t(0.25))
        lbl = am("ሰውነት መሄዱን ቀጠለ →", 34, color=C_P, weight=BOLD).move_to(UP * 1.4 + RIGHT * CX)
        fit(lbl, 6.4)
        self.play(FadeIn(lbl), run_time=c.t(0.1))
        self.finish_see(c, "Inertia · የኒውተን 1ኛ ሕግ", DOWN * 0.4 + RIGHT * CX)
