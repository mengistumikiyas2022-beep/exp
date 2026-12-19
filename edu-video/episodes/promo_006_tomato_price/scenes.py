"""Daily promo 6 — no rain, dearer tomatoes: supply falls, price rises (supply and demand)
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

C_S = "#22C55E"
C_D = "#38BDF8"


class TikTok(TikTokBase):
    HEAD = "MARKET"
    EASY = "ዝናብ ጠፋ…"
    OOPS = "ዋጋ ጨመረ!"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        tags = VGroup(am("ትናንት · 30 ብር", 44, color=INK, weight=BOLD), am("ዛሬ · 60 ብር", 44, color=C_BAD, weight=BOLD)
                      ).arrange(DOWN, buff=0.4).move_to(UP * 3.4 + RIGHT * CX)
        self.play(FadeIn(tags[0], shift=UP * 0.2), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(FadeIn(tags[1], shift=UP * 0.2), run_time=c.t(0.15))
        q = am("ለምን?", 60, color=C_ACC, weight=BOLD).move_to(UP * 1.3 + RIGHT * CX)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.tags, self.q = tags, q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ነጋዴዎች ስለፈለጉ ብቻ?", UP * 1.3 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.tags, self.wrong_g, rt=c.t(0.06))
        o = UP * 0.9 + RIGHT * (CX - 2.4)
        ax = VGroup(Arrow(o, o + UP * 3.6, buff=0, color=DIM, stroke_width=4), Arrow(o, o + RIGHT * 4.8, buff=0, color=DIM, stroke_width=4))
        py = lat("P", 32, color=DIM, weight=BOLD).next_to(ax[0].get_end(), LEFT, buff=0.1)
        qx = lat("Q", 32, color=DIM, weight=BOLD).next_to(ax[1].get_end(), DOWN, buff=0.1)
        d = Line(o + UP * 3.2 + RIGHT * 0.5, o + UP * 0.4 + RIGHT * 4.2, color=C_D, stroke_width=7)
        s = Line(o + UP * 0.4 + RIGHT * 0.5, o + UP * 3.2 + RIGHT * 4.2, color=C_S, stroke_width=7)
        dl = lat("D", 32, color=C_D, weight=BOLD).next_to(d.get_end(), RIGHT, buff=0.1)
        sl = lat("S", 32, color=C_S, weight=BOLD).next_to(s.get_end(), RIGHT, buff=0.1)
        self.play(FadeIn(ax), FadeIn(py), FadeIn(qx), Create(d), Create(s), FadeIn(dl), FadeIn(sl), run_time=c.t(0.15))
        e1 = Dot(line_intersection(d.get_start_and_end(), s.get_start_and_end()), color=WHITE, radius=0.1)
        self.play(FadeIn(e1, scale=0.5), run_time=c.t(0.06))
        k = 2.8 / 3.7
        s2 = Line(o + RIGHT * 0.5 + UP * (0.4 + 1.2 * k), o + RIGHT * 3.0 + UP * 3.2, color=C_BAD, stroke_width=7)
        sl2 = lat("S2", 32, color=C_BAD, weight=BOLD).next_to(s2.get_end(), RIGHT, buff=0.1)
        self.sfx("whoosh", -12)
        self.play(Transform(s, s2), Transform(sl, sl2), run_time=c.t(0.2))
        e2 = Dot(line_intersection(d.get_start_and_end(), s2.get_start_and_end()), color=C_BAD, radius=0.12)
        p1 = DashedLine(e1.get_center(), [o[0], e1.get_center()[1], 0], color=WHITE, stroke_width=3)
        p2 = DashedLine(e2.get_center(), [o[0], e2.get_center()[1], 0], color=C_BAD, stroke_width=3)
        l1 = lat("P1", 28, color=WHITE, weight=BOLD).next_to(p1.get_end(), LEFT, buff=0.12)
        l2 = lat("P2", 28, color=C_BAD, weight=BOLD).next_to(p2.get_end(), LEFT, buff=0.12)
        up = Arrow(p1.get_end() + LEFT * 0.75, p2.get_end() + LEFT * 0.75, buff=0, color=C_BAD, stroke_width=8, max_tip_length_to_length_ratio=0.5)
        self.play(FadeIn(e2, scale=0.5), Create(p1), Create(p2), FadeIn(l1), FadeIn(l2), run_time=c.t(0.12))
        self.play(GrowArrow(up), run_time=c.t(0.08))
        self.finish_see(c, "አቅርቦት ↓ → ዋጋ ↑", DOWN * 1.0 + RIGHT * CX)
