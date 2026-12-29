"""Daily promo 17 — lightning first, thunder later: light (3 × 10^8 m/s) vs sound in air (about 340 m/s).
Both come from the same flash; sound needs about 3 s per km, so count the seconds and divide by 3.
Render (portrait only): ASPECT=9:16 manim -r 1080,1920 --fps 30 --media_dir media scenes.py TikTok
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("promo9_scenes", HERE.parent / "promo_009_addis_cool" / "scenes.py")
P9 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P9)

CX = L["cx"]


def at(x, y):
    return RIGHT * (CX + x) + UP * y


C_LIGHT = "#FDE047"
C_SOUND = "#CBD5E1"
C_CLOUD = "#475569"
C_SKY = "#1E3A8A"


def cloud(w=1.0):
    puffs = VGroup(*[Circle(radius=r * w, fill_color=C_CLOUD, fill_opacity=1, stroke_width=0).shift(RIGHT * dx * w + UP * dy * w)
                     for r, dx, dy in ((0.42, -0.55, 0.0), (0.55, 0.0, 0.18), (0.45, 0.55, 0.02), (0.35, 0.95, -0.08), (0.35, -0.9, -0.08))])
    base = RoundedRectangle(corner_radius=0.2 * w, width=2.2 * w, height=0.45 * w, fill_color=C_CLOUD, fill_opacity=1,
                            stroke_width=0).shift(DOWN * 0.22 * w)
    return VGroup(puffs, base)


def bolt(h=1.4):
    pts = [(0.15, 0.5), (-0.2, 0.05), (0.05, 0.05), (-0.25, -0.5), (0.3, 0.12), (0.03, 0.12), (0.3, 0.5)]
    return Polygon(*[np.array([x * h, y * h, 0]) for x, y in pts], fill_color=C_LIGHT, fill_opacity=1,
                   stroke_color="#FFFFFF", stroke_width=2)


def arcs(center, n=3, r0=0.35, step=0.28, ang=0.9, color=C_SOUND):
    return VGroup(*[Arc(radius=r0 + i * step, start_angle=-ang / 2, angle=ang, color=color, stroke_width=6, arc_center=center)
                    for i in range(n)])


def listener(color="#F472B6"):
    head = Circle(radius=0.2, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Line(ORIGIN, DOWN * 0.6, color=color, stroke_width=7).next_to(head, DOWN, buff=0.02)
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * 0.42 + LEFT * 0.2, color=color, stroke_width=7),
                  Line(body.get_end(), body.get_end() + DOWN * 0.42 + RIGHT * 0.2, color=color, stroke_width=7))
    arms = Line(body.get_start() + DOWN * 0.15 + LEFT * 0.28, body.get_start() + DOWN * 0.15 + RIGHT * 0.28, color=color, stroke_width=7)
    return VGroup(head, body, legs, arms)


def tukul(w=1.0):
    wall = Rectangle(width=0.9 * w, height=0.6 * w, fill_color="#92400E", fill_opacity=1, stroke_width=0)
    roof = Polygon(LEFT * 0.62 * w, RIGHT * 0.62 * w, UP * 0.6 * w, fill_color="#CA8A04", fill_opacity=1, stroke_width=0)
    roof.next_to(wall, UP, buff=0)
    door = Rectangle(width=0.24 * w, height=0.36 * w, fill_color="#1F2937", fill_opacity=1, stroke_width=0)
    door.align_to(wall, DOWN)
    return VGroup(wall, roof, door)


def chip(text, color, maker=lat):
    t = maker(text, 30, color=BG, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=0.62, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "STORM"
    EASY = "ብልጭ…"
    OOPS = "ከዚያ ጓ!"

    def beat_hook(self, c):
        sky = RoundedRectangle(corner_radius=0.25, width=6.4, height=3.2, fill_color=C_SKY, fill_opacity=0.55, stroke_width=0).move_to(at(0, 3.7))
        cl = cloud(0.9).move_to(at(-1.3, 4.6))
        bt = bolt(1.5).next_to(cl, DOWN, buff=-0.1).shift(RIGHT * 0.1)
        hut = tukul(1.0).move_to(at(1.9, 2.6))
        man = listener().scale(0.75).next_to(hut, LEFT, buff=0.2).align_to(hut, DOWN)
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 0.7))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        easy = am(self.EASY, 44, color=C_LIGHT, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(sky), FadeIn(cl, shift=DOWN * 0.3), FadeIn(hut), FadeIn(man), FadeIn(card, shift=UP * 0.6),
                  FadeIn(head), run_time=c.t(0.12))
        flash = Rectangle(width=8.0, height=14.3, fill_color=WHITE, fill_opacity=0.35, stroke_width=0)
        self.sfx("sparkle", -10)
        self.add(flash)
        self.play(FadeIn(bt, scale=1.2), FadeIn(easy, scale=0.8), FadeOut(flash), run_time=0.35)
        self.play(bt.animate.set_opacity(0.3), run_time=0.12)
        self.play(bt.animate.set_opacity(1), run_time=0.12)
        c.until(c.dur * 0.55)
        oops = am(self.OOPS, 44, color=C_SOUND, weight=BOLD).move_to(easy)
        waves = arcs(bt.get_bottom() + RIGHT * 0.1, n=4, r0=0.4, step=0.35, ang=1.2)
        self.sfx("thud", -6)
        self.play(Transform(easy, oops), Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU),
                  LaggedStart(*[Create(a) for a in waves], lag_ratio=0.25), FadeOut(bt), run_time=c.t(0.2))
        self.play(Wiggle(man, scale_value=1.15), Indicate(easy, color=C_SOUND), run_time=c.left(0.6))
        self.card = VGroup(sky, cl, hut, man, card, head, easy, waves, bt)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.08))
        y = 3.6
        axis = Arrow(at(-3.0, y), at(3.0, y), buff=0, color=DIM, stroke_width=4, tip_length=0.2)
        tl = lat("t", 30, color=DIM, weight=BOLD).next_to(axis.get_end(), DOWN, buff=0.12)
        lc = chip("ብርሃን", C_LIGHT, am)
        lc.next_to(at(-2.3, y), UP, buff=0.25)
        sc = chip("ድምፅ", C_SOUND, am)
        sc.next_to(at(1.6, y), UP, buff=0.25)
        t0 = lat("t = 0", 26, color=C_LIGHT, weight=BOLD).next_to(at(-2.3, y), DOWN, buff=0.2)
        t1 = am("ቆይቶ…", 26, color=C_SOUND, weight=BOLD).next_to(at(1.6, y), DOWN, buff=0.2)
        d0 = Dot(at(-2.3, y), color=C_LIGHT, radius=0.1)
        d1 = Dot(at(1.6, y), color=C_SOUND, radius=0.1)
        self.play(GrowArrow(axis), FadeIn(tl), FadeIn(lc, shift=DOWN * 0.2), FadeIn(d0), FadeIn(t0), run_time=c.t(0.2))
        self.sfx("pop", -12)
        self.play(FadeIn(sc, shift=DOWN * 0.2), FadeIn(d1), FadeIn(t1), run_time=c.t(0.15))
        q = am("ለምን?", 60, color=C_ACC, weight=BOLD).move_to(at(0, 1.5))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.1))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(axis, tl, lc, sc, t0, t1, d0, d1), q
        self.sc, self.t1, self.d1 = sc, t1, d1

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.05))
        self.wrong_g = self.show_wrong(c, "ነጎድጓዱ ዘግይቶ ይፈጠራል? አይደለም!", at(0, 1.6))
        # both are made by the same flash: the sound chip slides back to t = 0, right under the light
        both = am("ሁለቱም t = 0 ላይ ይፈጠራሉ", 32, color=C_GOOD, weight=BOLD).move_to(at(0, 0.1))
        fit(both, 6.4)
        tgt = self.sc.copy().next_to(self.ask_g[2], UP, buff=0.12)
        self.sfx("pop", -10)
        self.play(self.sc.animate.move_to(tgt), FadeOut(self.t1), FadeOut(self.d1), FadeIn(both, shift=UP * 0.2),
                  run_time=c.left(0.7))
        self.wrong_g.add(both)

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.05))
        title = chip("Speed of Sound", C_ACCENT).move_to(at(0, 5.0))
        y = 2.3
        x0, x3 = -2.5, 2.3
        kx = [x0 + (x3 - x0) * k / 3 for k in range(4)]
        cl = cloud(0.6).move_to(at(x0, 3.9))
        bt = bolt(1.0).next_to(cl, DOWN, buff=-0.08)
        src = at(x0, y)
        ground = Line(at(-3.1, y), at(3.0, y), color=DIM, stroke_width=4)
        ticks = VGroup(*[Line(at(x, y - 0.12), at(x, y + 0.12), color=DIM, stroke_width=4) for x in kx])
        km = VGroup(*[lat(f"{k} km", 24, color=DIM, weight=BOLD).next_to(ticks[k], DOWN, buff=0.12) for k in range(4)])
        man = listener().scale(0.7).next_to(at(x3, y), UP, buff=0.02).shift(RIGHT * 0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(cl), Create(ground), FadeIn(ticks), FadeIn(km), FadeIn(man),
                  run_time=c.t(0.08))
        c.until(c.onset(1, 0.2) - 0.1)
        # the flash: light reaches 3 km in 10 microseconds, so on screen it is instant
        flash = Rectangle(width=8.0, height=14.3, fill_color=WHITE, fill_opacity=0.3, stroke_width=0)
        dot = Dot(src, color=C_LIGHT, radius=0.13)
        self.add(flash)
        self.sfx("sparkle", -10)
        self.play(FadeIn(bt, scale=1.2), FadeOut(flash), run_time=0.25)
        self.play(dot.animate.move_to(at(x3, y)), run_time=0.25, rate_func=linear)
        trail = Line(src, at(x3, y), color=C_LIGHT, stroke_width=5)
        ll = am("ብርሃን: 300 000 km/s", 26, color=C_LIGHT, weight=BOLD).move_to(at(0.6, 4.2))
        self.play(FadeIn(trail), FadeIn(ll), Flash(man[0], color=C_LIGHT, flash_radius=0.4), run_time=c.t(0.06))
        self.play(FadeOut(trail), FadeOut(dot), run_time=0.2)
        c.until(c.onset(2, 0.45) - 0.1)
        # the sound: a wavefront ring that needs 3 s for every km, with a stopwatch beside it
        r = ValueTracker(0.0)              # km travelled by the sound
        unit = (x3 - x0) / 3

        def ring_arc(d, i):
            rad = max(0.02, (r.get_value() - d) * unit)
            ang = min(1.4, 2 * np.arcsin(min(1.0, 0.95 / rad)))   # keep the front inside the band (|dy| <= 0.95)
            return Arc(radius=rad, start_angle=-ang / 2, angle=ang, arc_center=src, stroke_width=7 - 2 * i,
                       stroke_color=C_SOUND, stroke_opacity=1 - 0.3 * i, fill_opacity=0)
        ring = always_redraw(lambda: VGroup(*[ring_arc(d, i) for i, d in enumerate((0.0, 0.12, 0.24)) if r.get_value() > d + 0.02]))
        clock = always_redraw(lambda: lat(f"t = {3.0 * r.get_value():.1f} s", 38, color=C_SOUND, weight=BOLD).move_to(at(0, 0.3)))
        sl = am("ድምፅ: 340 m/s", 30, color=C_SOUND, weight=BOLD).move_to(at(0, 1.0))
        self.add(ring, clock)
        self.play(FadeIn(sl), run_time=0.2)
        secs = VGroup()
        run_total = max(2.4, min(4.8, c.dur - c.elapsed - 2.8))
        for k in (1, 2, 3):
            self.play(r.animate.set_value(k), run_time=run_total / 3, rate_func=linear)
            lab = lat(f"{3 * k} s", 26, color=C_ACC, weight=BOLD).next_to(km[k], DOWN, buff=0.1)
            secs.add(lab)
            self.sfx("tick", -12)
            self.play(FadeIn(lab, scale=0.6), Indicate(ticks[k], color=C_ACC), run_time=0.15)
        self.sfx("thud", -8)
        self.play(Wiggle(man, scale_value=1.15), run_time=0.3)
        ring.clear_updaters()
        clock.clear_updaters()
        self.finish_see(c, "3 ሰከንድ ≈ 1 km", at(0, -0.8))
