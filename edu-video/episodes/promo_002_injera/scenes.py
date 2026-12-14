"""Daily promo 2 — "half an injera plus a third" (vertical Shorts/TikTok, about 45 s).

Arc: a question that looks easy → ½ + ⅓ on two injeras → the quick slip (2/5) shown to be smaller than a half →
cut the injera into 6: 3/6 + 2/6 = 5/6, seen → brand → every subject, every day → send it to the student at
home → subscribe. The last four beats (and their narration) are promo 1's, reused word for word.

Maths check: 1/2 + 1/3 = 3/6 + 2/6 = 5/6 ≈ 0.83. The slip adds tops and bottoms: (1+1)/(2+3) = 2/5 = 0.4 < 1/2,
so adding a third would have made the amount smaller. Nothing in the copy claims numbers about the channel.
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
C_INJ = "#E8D3A8"      # injera
C_EYE = "#B9975B"      # its "eyes"
C_HALF = "#38BDF8"     # the half
C_THIRD = "#F97316"    # the third

_vs.SUB_COLOURS += [(r"2/5", C_BAD), (r"5/6", C_GOOD)]


def injera(r=1.5, seed=1):
    """A round injera with its little holes."""
    disk = Circle(radius=r, fill_color=C_INJ, fill_opacity=1, stroke_color=C_EYE, stroke_width=4)
    rng = np.random.default_rng(seed)
    eyes = VGroup()
    for _ in range(46):
        a, d = rng.uniform(0, TAU), r * np.sqrt(rng.uniform(0.02, 0.9))
        eyes.add(Dot(radius=rng.uniform(0.025, 0.05), color=C_EYE).move_to([d * np.cos(a), d * np.sin(a), 0]))
    return VGroup(disk, eyes)


def piece(r, start, angle, color, opacity=0.78):
    return Sector(radius=r, start_angle=start, angle=angle, fill_color=color, fill_opacity=opacity,
                  stroke_color=WHITE, stroke_width=3)


def cuts(r, n, center=ORIGIN, start=PI / 2):
    return VGroup(*[Line(center, center + r * np.array([np.cos(start + i * TAU / n), np.sin(start + i * TAU / n), 0]),
                         color="#5B3A1A", stroke_width=4) for i in range(n)])


class Promo2(P1.Promo):
    EPISODE = HERE

    # ---------------------------------------------------------------- 1. looks easy, many slip
    def beat_hook(self, c):
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.3, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(UP * 2.6 + RIGHT * CX)
        head = lat("EXAM", 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.2)
        easy = am("ቀላል ነው… 😎", 42, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(card, shift=UP * 0.8), FadeIn(head), FadeIn(easy), run_time=c.t(0.18))
        c.until(c.dur * 0.5)
        oops = am("ብዙዎች ይሳሳታሉ!", 42, color=C_BAD, weight=BOLD).move_to(easy)
        self.sfx("boing", -10)
        self.play(Transform(easy, oops), Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU), run_time=c.t(0.2))
        self.play(Indicate(easy, color=C_BAD), run_time=c.left(0.6))
        self.card = VGroup(card, head, easy)

    # ---------------------------------------------------------------- 2. ½ injera + ⅓ injera = ?
    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        r = 1.35
        a = injera(r, 1).move_to(UP * 4.6 + RIGHT * (CX - 1.75))
        b = injera(r, 2).move_to(UP * 4.6 + RIGHT * (CX + 1.75))
        plus = lat("+", 70, color=INK, weight=BOLD).move_to(UP * 4.6 + RIGHT * CX)
        self.play(FadeIn(a, scale=0.6), FadeIn(b, scale=0.6), FadeIn(plus), run_time=c.t(0.15))
        half = piece(r, PI / 2, PI, C_HALF).move_arc_center_to(a[0].get_center())
        third = piece(r, PI / 2, TAU / 3, C_THIRD).move_arc_center_to(b[0].get_center())
        lh = lat("½", 64, color=C_HALF, weight=BOLD).next_to(a, DOWN, buff=0.3)
        lt = lat("⅓", 64, color=C_THIRD, weight=BOLD).next_to(b, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(half), FadeIn(lh, shift=UP * 0.2), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(FadeIn(third), FadeIn(lt, shift=UP * 0.2), run_time=c.t(0.15))
        q = am("= ?", 80, color=C_ACC, weight=BOLD).move_to(UP * 1.7 + RIGHT * CX)
        self.play(FadeIn(q, scale=0.5), run_time=c.t(0.12))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.2), run_time=c.left(0.6))
        self.ask_g = VGroup(a, b, plus, half, third, lh, lt)
        self.q = q

    # ---------------------------------------------------------------- 3. the slip: 2/5 is less than a half
    def beat_wrong(self, c):
        slip = VGroup(lat("½ + ⅓ =", 54, color=INK, weight=BOLD), lat("2/5", 64, color=C_BAD, weight=BOLD)
                      ).arrange(RIGHT, buff=0.3).move_to(self.q)
        self.play(Transform(self.q, slip), run_time=c.t(0.12))
        how = am("(1+1) / (2+3)", 34, color=DIM).next_to(slip, DOWN, buff=0.3)
        self.play(FadeIn(how, shift=UP * 0.2), run_time=c.t(0.1))
        c.until(c.dur * 0.45)
        # put 2/5 next to a half: it is smaller
        r = 0.95
        base = DOWN * 0.75
        h = VGroup(injera(r, 3), ).move_to(base + RIGHT * (CX - 1.6))
        f = VGroup(injera(r, 4), ).move_to(base + RIGHT * (CX + 1.6))
        hp = piece(r, PI / 2, PI, C_HALF).move_arc_center_to(h[0][0].get_center())
        fp = piece(r, PI / 2, TAU * 2 / 5, C_BAD).move_arc_center_to(f[0][0].get_center())
        hl = lat("½", 44, color=C_HALF, weight=BOLD).next_to(h, DOWN, buff=0.2)
        fl = lat("2/5", 44, color=C_BAD, weight=BOLD).next_to(f, DOWN, buff=0.2)
        lt = lat(">", 64, color=INK, weight=BOLD).move_to(base + RIGHT * CX)
        self.play(FadeIn(h), FadeIn(f), FadeIn(hp), FadeIn(fp), FadeIn(hl), FadeIn(fl), run_time=c.t(0.15))
        self.play(FadeIn(lt, scale=0.5), run_time=c.t(0.08))
        cross = x_mark(r=0.38).next_to(slip, RIGHT, buff=0.25)
        self.sfx("wrong", -10)
        self.play(Create(cross), Indicate(fp, color=C_BAD), run_time=c.left(0.6))
        self.wrong_g = VGroup(self.q, how, h, f, hp, fp, hl, fl, lt, cross)

    # ---------------------------------------------------------------- 4. cut into 6: 3/6 + 2/6 = 5/6
    def beat_see(self, c):
        self.drop(self.wrong_g, rt=c.t(0.06))
        a, b, _, half, third, lh, lt = self.ask_g
        ra, rb = a[0].get_center(), b[0].get_center()
        r = a[0].width / 2
        self.sfx("whoosh", -12)
        self.play(Create(cuts(r, 6, ra)), Create(cuts(r, 6, rb)), run_time=c.t(0.14))
        n36 = lat("3/6", 54, color=C_HALF, weight=BOLD).move_to(lh)
        n26 = lat("2/6", 54, color=C_THIRD, weight=BOLD).move_to(lt)
        self.play(Transform(lh, n36), Transform(lt, n26), run_time=c.t(0.1))
        # bring all the coloured slices onto one injera
        r2 = 1.3
        tgt = injera(r2, 5).move_to(DOWN * 0.75 + RIGHT * CX)
        cen = tgt[0].get_center()
        self.play(FadeIn(tgt, scale=0.7), run_time=c.t(0.08))
        s_half = VGroup(*[piece(r2, PI / 2 + i * TAU / 6, TAU / 6, C_HALF) for i in range(3)])
        s_third = VGroup(*[piece(r2, PI / 2 + (3 + i) * TAU / 6, TAU / 6, C_THIRD) for i in range(2)])
        for s in [*s_half, *s_third]:
            s.move_arc_center_to(cen)
        self.play(TransformFromCopy(half, s_half), run_time=c.t(0.12))
        self.play(TransformFromCopy(third, s_third), run_time=c.t(0.12))
        self.play(Create(cuts(r2, 6, cen)), run_time=0.3)
        ans = lat("5/6", 84, color=C_GOOD, weight=BOLD).move_to(UP * 1.55 + RIGHT * (CX - 0.3))
        ok = check_mark(r=0.4).next_to(ans, RIGHT, buff=0.35)
        self.sfx("ding", -8)
        self.play(Write(ans), Create(ok), run_time=c.t(0.12))
        self.play(Indicate(ans, color=C_GOOD, scale_factor=1.15), run_time=c.left(0.6))
        self.keep = Group(*[m for m in self.mobjects if m is not self._sub])


class TikTok(Promo2):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("ask") as c:
            self.beat_ask(c)
        with self.cue("wrong") as c:
            self.beat_wrong(c)
        with self.cue("see") as c:
            self.beat_see(c)
        with self.cue("brand") as c:
            self.beat_brand_promo(c)
        with self.cue("subjects") as c:
            self.beat_subjects(c)
        with self.cue("family") as c:
            self.beat_family(c)
        with self.cue("cta") as c:
            self.beat_cta(c)
        self.wait(0.6)
