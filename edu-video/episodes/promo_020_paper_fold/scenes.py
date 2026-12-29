"""Daily promo 20 — folding a 0.1 mm sheet 20 times: geometric sequence t_n = 0.1 mm × 2^n.
2^10 = 1024 layers ≈ 10 cm, 2^15 = 32 768 ≈ 3.3 m, 2^20 = 1 048 576 ≈ 104.9 m. The trap is the arithmetic guess
20 × 0.1 mm = 2 mm. (A thought experiment: real paper can't be folded anywhere near 20 times.)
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

import voicesync as _vs  # noqa: E402

# promo 1 colours a lone "0" red in captions; here it would turn the 0 of "0.1 mm" red, so drop that rule
_vs.SUB_COLOURS[:] = [p for p in _vs.SUB_COLOURS if p[0] != r"\b0\b"]

CX = L["cx"]


def at(x, y):
    return RIGHT * (CX + x) + UP * y


C_PAPER = "#F8FAFC"
C_LINE = "#93C5FD"
C_FOLD = "#CBD5E1"
C_BAR = "#F8FAFC"
C_PENCIL = "#FACC15"
C_BLD = "#64748B"


def chip(text, color, maker=lat):
    t = maker(text, 30, color=BG, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.2, width=t.width + 0.5, height=0.62, fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def half_sheet(w, h, shade=C_PAPER):
    r = Rectangle(width=w, height=h, fill_color=shade, fill_opacity=1, stroke_color="#94A3B8", stroke_width=2)
    lines = VGroup(*[Line(r.get_left() + RIGHT * 0.08 + UP * y, r.get_right() + LEFT * 0.08 + UP * y, color=C_LINE, stroke_width=2)
                     for y in np.linspace(-h / 2 + 0.25, h / 2 - 0.25, 5)])
    return VGroup(r, lines.move_to(r))


def pencil(h=2.9):
    body = Rectangle(width=0.3, height=h * 0.86, fill_color=C_PENCIL, fill_opacity=1, stroke_width=0)
    tip = Polygon(LEFT * 0.15, RIGHT * 0.15, UP * h * 0.14, fill_color="#FDE68A", fill_opacity=1, stroke_width=0)
    tip.next_to(body, UP, buff=0)
    lead = Polygon(LEFT * 0.04, RIGHT * 0.04, UP * h * 0.04, fill_color="#334155", fill_opacity=1, stroke_width=0)
    lead.move_to(tip.get_top() + DOWN * h * 0.02)
    rubber = Rectangle(width=0.3, height=0.18, fill_color="#F472B6", fill_opacity=1, stroke_width=0).align_to(body, DOWN)
    return VGroup(body, tip, lead, rubber)


def person(h=1.5, color="#F472B6"):
    s = h / 1.5
    head = Circle(radius=0.17 * s, fill_color=color, fill_opacity=1, stroke_width=0)
    body = RoundedRectangle(corner_radius=0.1 * s, width=0.42 * s, height=0.7 * s, fill_color=color, fill_opacity=1, stroke_width=0)
    legs = VGroup(*[Rectangle(width=0.14 * s, height=0.55 * s, fill_color=color, fill_opacity=1, stroke_width=0) for _ in range(2)]
                  ).arrange(RIGHT, buff=0.08 * s)
    return VGroup(head, body, legs).arrange(DOWN, buff=0.03 * s)


def building(h=2.76, w=1.2):
    b = Rectangle(width=w, height=h, fill_color=C_BLD, fill_opacity=1, stroke_width=0)
    rows, cols = 11, 3
    wins = VGroup(*[Rectangle(width=0.18, height=0.13, fill_color="#FDE68A", fill_opacity=0.8, stroke_width=0)
                    for _ in range(rows * cols)]).arrange_in_grid(rows=rows, cols=cols, buff=(0.17, (h - 0.4 - rows * 0.13) / (rows - 1)))
    return VGroup(b, wins.move_to(b))


class TikTok(P9.TikTokBase):
    EPISODE = HERE
    HEAD = "PAPER"
    EASY = "ቀጭን ደብተር ወረቀት…"
    OOPS = "20 ጊዜ ቢታጠፍ?"

    def beat_hook(self, c):
        W, H = 3.2, 2.2
        ctr = at(0, 3.6)
        left = half_sheet(W / 2, H).move_to(ctr + LEFT * W / 4)
        right = half_sheet(W / 2, H).move_to(ctr + RIGHT * W / 4)
        count = lat("0 / 20", 30, color=C_ACC, weight=BOLD).move_to(at(2.3, 5.0))
        card = RoundedRectangle(corner_radius=0.2, width=6.0, height=2.0, fill_color=C_CARD, fill_opacity=1,
                                stroke_color=C_ACCENT, stroke_width=4).move_to(at(0, 0.6))
        head = lat(self.HEAD, 30, color=C_ACCENT, weight=BOLD).next_to(card.get_top(), DOWN, buff=0.18)
        easy = am(self.EASY, 42, color=C_GOOD, weight=BOLD).move_to(card).shift(DOWN * 0.15)
        self.sfx("whoosh", -10)
        self.play(FadeIn(left), FadeIn(right), FadeIn(count), FadeIn(card, shift=UP * 0.6), FadeIn(head), FadeIn(easy),
                  run_time=c.t(0.14))
        c.until(c.dur * 0.25)
        # fold 1: the right half flips over onto the left half
        self.sfx("whoosh", -14)
        self.play(Rotate(right, PI, axis=UP, about_point=ctr), run_time=c.t(0.12))
        right[0].set_fill(C_FOLD)
        c1 = lat("1 / 20", 30, color=C_ACC, weight=BOLD).move_to(count)
        self.play(Transform(count, c1), run_time=0.2)
        c.until(c.dur * 0.55)
        oops = am(self.OOPS, 42, color=C_ACC, weight=BOLD).move_to(easy)
        folded = VGroup(left, right)
        top_half_axis = folded.get_center()
        c2 = lat("2 / 20", 30, color=C_ACC, weight=BOLD).move_to(count)
        self.sfx("boing", -10)
        # fold 2: the top half flips down over the bottom half
        top = VGroup(*[m.copy() for m in folded])
        for m in top:
            m.stretch(0.5, 1, about_edge=UP)
        for m in folded:
            m.stretch(0.5, 1, about_edge=DOWN)
        self.add(top)
        self.play(Rotate(top, PI, axis=RIGHT, about_point=top_half_axis), Transform(easy, oops), Transform(count, c2),
                  Wiggle(card, scale_value=1.05, rotation_angle=0.05 * TAU), run_time=c.t(0.18))
        top[0][0].set_fill(C_FOLD)
        self.play(Indicate(easy, color=C_ACC), run_time=c.left(0.6))
        self.card = VGroup(card, head, easy, folded, top, count)

    def beat_ask(self, c):
        self.drop(self.card, rt=c.t(0.06))
        bar = Rectangle(width=4.6, height=0.06, fill_color=C_BAR, fill_opacity=1, stroke_width=0).move_to(at(0, 3.6))
        one = am("1 ወረቀት", 30, color=INK, weight=BOLD).next_to(bar, UP, buff=0.35)
        self.play(GrowFromCenter(bar), FadeIn(one), run_time=c.t(0.1))
        # a magnifier shows how thin it is
        lens = Circle(radius=0.75, stroke_color=C_ACC, stroke_width=6).move_to(bar.get_right() + LEFT * 0.6 + DOWN * 1.0)
        handle = Line(lens.get_corner(DR) + UL * 0.2, lens.get_corner(DR) + DR * 0.35, color=C_ACC, stroke_width=10)
        zoom = Rectangle(width=1.2, height=0.24, fill_color=C_BAR, fill_opacity=1, stroke_width=0).move_to(lens)
        mm = lat("0.1 mm", 34, color=C_ACC, weight=BOLD).next_to(lens, LEFT, buff=0.35)
        self.play(Create(lens), Create(handle), FadeIn(zoom), Write(mm), run_time=c.t(0.14))
        c.until(c.onset(1, 0.4) - 0.1)
        x20 = chip("× 20 ማጠፍ", C_ACCENT, am).move_to(at(0, 1.3))
        q = am("ውፍረቱ ስንት?", 56, color=C_ACC, weight=BOLD).move_to(at(0, 0.2))
        self.sfx("pop", -12)
        self.play(FadeIn(x20, shift=UP * 0.2), run_time=c.t(0.08))
        self.play(FadeIn(q, scale=0.6), run_time=c.t(0.08))
        self.play(Indicate(q, color=C_ACC, scale_factor=1.15), run_time=c.left(0.6))
        self.ask_g, self.q = VGroup(bar, one, lens, handle, zoom, mm, x20), q

    def beat_wrong(self, c):
        self.drop(self.q, rt=c.t(0.06))
        self.wrong_g = self.show_wrong(c, "20 × 0.1 = 2 mm? አይደለም!", at(0, 0.3))

    def beat_see(self, c):
        self.drop(self.ask_g, self.wrong_g, rt=c.t(0.04))
        title = chip("Geometric Sequence", C_ACCENT).move_to(at(0, 5.0))
        pitch, th = 0.105, 0.08
        bottom = at(-1.0, 1.6)
        layer = lambda: Rectangle(width=2.6, height=th, fill_color=C_BAR, fill_opacity=1, stroke_color="#94A3B8", stroke_width=1)
        stack = VGroup(layer().move_to(bottom + UP * th / 2))
        n_txt = lambda n: VGroup(am("ማጠፍ", 30, color=DIM, weight=BOLD), lat(f"n = {n}", 34, color=INK, weight=BOLD)).arrange(DOWN, buff=0.1)
        l_txt = lambda n: lat(str(2 ** n), 40, color=C_ACC, weight=BOLD)
        info = VGroup(n_txt(0), l_txt(0)).arrange(DOWN, buff=0.25).move_to(at(1.9, 2.4))
        lay_lbl = am("ንብርብር", 26, color=C_ACC, weight=BOLD).next_to(info, DOWN, buff=0.1)
        rd = lat("0.1 mm × 2ⁿ", 40, color=C_ACC, weight=BOLD).move_to(at(0, 0.6))
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(stack), FadeIn(info), FadeIn(lay_lbl), run_time=c.t(0.05))
        for n in range(1, 5):
            new = stack.copy()
            tgt = new.copy().next_to(stack, UP, buff=pitch - th)
            new_info = VGroup(n_txt(n), l_txt(n)).arrange(DOWN, buff=0.25).move_to(info)
            self.sfx("pop", -14)
            anims = [new.animate(path_arc=-PI / 2).move_to(tgt.get_center()), Transform(info, new_info)]
            if n == 2:
                anims.append(Write(rd))
            self.play(*anims, run_time=c.t(0.045))
            stack = VGroup(*stack, *new)
            self.add(stack)
        self.play(Indicate(rd, color=C_ACC, scale_factor=1.08), run_time=c.t(0.02))
        # pull back three times: n = 10 next to a pencil, n = 15 next to a person, n = 20 next to a 100 m building
        self.drop(stack, info, lay_lbl, rt=c.t(0.03))
        base_y = 1.55
        bx, rx = 0.3, 1.9
        top_h = 2.9

        def panel(n, ref, ref_lbl, bar_h, lbl):
            bar = Rectangle(width=0.9, height=bar_h, fill_color=C_BAR, fill_opacity=1, stroke_width=0)
            bar.move_to(at(bx, base_y + bar_h / 2))
            ref.move_to(at(rx, base_y + ref.height / 2))
            rl = am(ref_lbl, 24, color=DIM, weight=BOLD).next_to(ref, DOWN, buff=0.1)
            fit(rl, 1.6)
            bl = VGroup(lat(f"n = {n}", 30, color=INK, weight=BOLD), am(lbl, 34, color=C_ACC, weight=BOLD)).arrange(DOWN, buff=0.1)
            bl.next_to(bar, LEFT, buff=0.35).align_to(bar, UP)
            if bl.get_top()[1] > 4.4:
                bl.shift(DOWN * (bl.get_top()[1] - 4.4))
            return VGroup(bar, ref, rl, bl)
        ground = Line(at(-3.0, base_y), at(3.0, base_y), color=DIM, stroke_width=3)
        A = panel(10, pencil(top_h), "እርሳስ", top_h * 102.4 / 175, "≈ 10 cm")
        B = panel(15, person(top_h * 1.7 / 3.28), "ሰው 1.7 m", top_h, "≈ 3.3 m")
        Cc = panel(20, building(top_h * 100 / 104.9), "100 m", top_h, "≈ 105 m")
        pivot = at(bx, base_y)
        self.play(Create(ground), GrowFromEdge(A[0], DOWN), *[FadeIn(m) for m in A[1:]], run_time=c.t(0.09))
        self.wait(c.t(0.03))
        for old, new, k in ((A, B, 102.4 / 3276.8), (B, Cc, 3276.8 / 104857.6)):
            self.play(FadeOut(old[2]), FadeOut(old[3]), run_time=0.2)
            self.sfx("whoosh", -12)
            self.play(VGroup(old[0], old[1]).animate.scale(k, about_point=pivot).set_opacity(0), GrowFromEdge(new[0], DOWN), *[FadeIn(m, shift=DOWN * 0.3) for m in new[1:]],
                      run_time=c.t(0.09))
            self.remove(old, *old)
            if new is B:
                self.wait(c.t(0.03))
        self.sfx("ding", -10)
        self.play(Indicate(Cc[3][1], color=C_ACC, scale_factor=1.1), run_time=c.t(0.05))
        self.finish_see(c, "መደመር አይደለም፤\nበእጥፍ ማደግ ነው", at(0, -0.75))
