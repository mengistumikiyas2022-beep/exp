"""Daily promo 9 — why Addis is cooler than Dire Dawa: about 6.5 C cooler per 1000 m of height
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
    EASY = "ቀላል ነው…"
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

C_HI = "#38BDF8"
C_LO = "#F97316"
C_LAND = "#16A34A"


class TikTok(TikTokBase):
    HEAD = "WEATHER"
    EASY = "ወደ ድሬዳዋ ጉዞ…"
    OOPS = "ሞቀ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        a = am("አዲስ አበባ · ቀዝቃዛ", 40, color=C_HI, weight=BOLD)
        d = am("ድሬዳዋ · ሞቃት", 40, color=C_LO, weight=BOLD)
        g = VGroup(a, d).arrange(DOWN, buff=0.5).move_to(UP * 3.3 + RIGHT * CX)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=c.t(0.15))
        self.play(FadeIn(d, shift=UP * 0.2), run_time=c.t(0.15))
        q = am("ለምን?", 60, color=C_ACC, weight=BOLD).move_to(UP * 1.2 + RIGHT * CX)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = g, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ለፀሐይ ስለሚቀርብ? አይደለም!", UP * 1.2 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.06))
        base = UP * 0.4
        land = Polygon(base + RIGHT * (CX - 3.2), base + RIGHT * (CX - 1.4) + UP * 3.4, base + RIGHT * (CX + 0.4) + UP * 3.4,
                       base + RIGHT * (CX + 2.4) + UP * 1.6, base + RIGHT * (CX + 3.2) + UP * 1.6, base + RIGHT * (CX + 3.2),
                       fill_color=C_LAND, fill_opacity=0.5, stroke_color=C_LAND, stroke_width=4)
        self.play(FadeIn(land), run_time=c.t(0.1))
        pa = Dot(base + RIGHT * (CX - 0.5) + UP * 3.4, color=C_HI, radius=0.14)
        pd = Dot(base + RIGHT * (CX + 2.8) + UP * 1.6, color=C_LO, radius=0.14)
        la = am("አዲስ አበባ\n2350 m", 28, color=C_HI, weight=BOLD).next_to(pa, UP, buff=0.15)
        ld = am("ድሬዳዋ\n1200 m", 28, color=C_LO, weight=BOLD).next_to(pd, UP, buff=0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(pa), FadeIn(la), FadeIn(pd), FadeIn(ld), run_time=c.t(0.15))
        lvl = DashedLine(pd.get_center(), [pa.get_center()[0], pd.get_center()[1], 0], color=C_LO, stroke_width=3)
        h = DoubleArrow([pa.get_center()[0], pd.get_center()[1], 0], pa.get_center() + DOWN * 0.15, buff=0, color=INK, stroke_width=5, tip_length=0.2)
        bt = lat("≈ 1150 m", 30, color=INK, weight=BOLD).next_to(h, LEFT, buff=0.15)
        self.play(Create(lvl), GrowFromCenter(h), FadeIn(bt), run_time=c.t(0.12))
        rule = am("ከፍታ +1000 m → ሙቀት −6.5°C", 34, color=C_ACC, weight=BOLD).move_to(DOWN * 0.1 + RIGHT * CX)
        fit(rule, 6.6)
        self.play(Write(rule), run_time=c.t(0.15))
        self.finish_see(c, "≈ 7°C ይቀዘቅዛል", DOWN * 1.15 + RIGHT * CX)
