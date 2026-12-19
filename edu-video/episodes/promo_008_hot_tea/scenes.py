"""Daily promo 8 — sugar dissolves faster in hot tea: faster particles (kinetic energy)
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

C_HOT = "#F97316"
C_COLD = "#38BDF8"
C_SUG = "#F8FAFC"


def cup(color, label):
    body = RoundedRectangle(corner_radius=0.3, width=2.4, height=2.6, stroke_color=WHITE, stroke_width=4,
                            fill_color=color, fill_opacity=0.25)
    t = am(label, 34, color=color, weight=BOLD).next_to(body, UP, buff=0.2)
    return VGroup(body, t)


class TikTok(TikTokBase):
    HEAD = "TEA"
    EASY = "ስኳር ጨመርን…"
    OOPS = "ቀዝቃዛው ዘገየ! 🐢"

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        hot = cup(C_HOT, "ትኩስ 🔥").move_to(UP * 3.2 + RIGHT * (CX - 1.6))
        cold = cup(C_COLD, "ቀዝቃዛ 🧊").move_to(UP * 3.2 + RIGHT * (CX + 1.6))
        self.play(FadeIn(hot), FadeIn(cold), run_time=c.t(0.12))
        cubes = VGroup(*[Square(side_length=0.45, fill_color=C_SUG, fill_opacity=1, stroke_width=0).move_to(g[0].get_center() + DOWN * 0.7) for g in (hot, cold)])
        self.sfx("pop", -12)
        self.play(FadeIn(cubes, shift=DOWN * 0.4), run_time=c.t(0.12))
        self.play(cubes[0].animate.scale(0.15).set_opacity(0.2), cubes[1].animate.scale(0.8), run_time=c.t(0.3))
        q = am("ሙቀቱ ምን አደረገ? 🤔", 52, color=C_ACC, weight=BOLD).move_to(UP * 0.9 + RIGHT * CX)
        fit(q, 6.6)
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(hot, cold, cubes), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "ስኳሩ ቀለጠ? አይደለም!", UP * 0.9 + RIGHT * CX)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.06))
        boxes = []
        for dx, col, lab in ((-1.6, C_HOT, "ትኩስ 🔥"), (1.6, C_COLD, "ቀዝቃዛ 🧊")):
            b = Square(side_length=2.8, stroke_color=col, stroke_width=5).move_to(UP * 3.0 + RIGHT * (CX + dx))
            t = am(lab, 32, color=col, weight=BOLD).next_to(b, UP, buff=0.15)
            boxes.append(VGroup(b, t))
        self.play(*[FadeIn(b) for b in boxes], run_time=c.t(0.08))
        rng = np.random.default_rng(8)
        anims = []
        for b, step, col in ((boxes[0], 1.0, C_HOT), (boxes[1], 0.25, C_COLD)):
            cen = b[0].get_center()
            dots = VGroup(*[Dot(cen + np.array([rng.uniform(-1.1, 1.1), rng.uniform(-1.1, 1.1), 0]), radius=0.08, color=col) for _ in range(14)])
            self.add(dots)
            for d in dots:
                v = np.array([rng.uniform(-1, 1), rng.uniform(-1, 1), 0])
                tgt = np.clip(d.get_center() + v * step - cen, -1.2, 1.2) + cen
                anims.append(d.animate.move_to(tgt))
        self.sfx("whoosh", -12)
        self.play(*anims, run_time=c.t(0.25), rate_func=there_and_back)
        fast = am("ፈጣን → ስኳሩን ቶሎ ይበትኑታል", 32, color=C_HOT, weight=BOLD).move_to(UP * 0.9 + RIGHT * CX)
        fit(fast, 6.6)
        self.play(FadeIn(fast), run_time=c.t(0.1))
        self.finish_see(c, "ሙቀት ↑ → ቅንጣቶች ፈጣን", DOWN * 0.7 + RIGHT * CX)
