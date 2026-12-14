"""2017 E.C. Maths (Natural) · Question 7 — favorable outcomes = the outcomes that ensure an event happens (answer A).

What the animation shows (a fair die, chosen for the demo; the question gives no numbers):
    * hook: six die faces; two plain white labels "እኩል ዕድል ያላቸው?" and "event-ን የሚያረጋግጡ?" swap places — the trap
      against the answer, neither coloured or singled out.
    * question card: exact wording, "favorable outcomes" in orange; "insure (= ensure)" note on option A.
    * trap: D's "equal chance" boxed in pink with "P(E) = n(E)/n(S) → equally likely?" — the formula students remember.
    * lab: a big die rolls; the sample space S = {1, …, 6} builds face by face (blue box, live n(S) counter).
      Event E = even number: faces 2, 4, 6 outlined orange. An "E lamp": roll 4 → lamp lights ✓, roll 3 → stays dark ✗.
      Each outcome is tested in turn: 2, 4, 6 each light the lamp (they ENSURE E) — live n(E) counts 0 → 3.
      P(E) = n(E)/n(S) = 3/6 = 1/2 with a probability bar filling to 0.50.
      Equally likely: every face gets 1/6 (pink) and a pie of six equal slices — but only 3 slices turn orange.
      Sample space = the whole blue box (all outcomes) · simple event = one face, {5}, in a teal box.
Colour code: favorable / event E -> orange · sample space S -> blue · equally likely (1/6) -> pink · simple event -> teal.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_FAV = "#FB923C"     # favorable outcomes / event E -> orange
C_S = "#38BDF8"       # sample space S -> blue
C_EQ = "#F472B6"      # equally likely (1/6 each) -> pink
C_SIM = "#2DD4BF"     # simple event {5} -> teal
LAMP_OFF = "#334155"
FACE = "#F8FAFC"
PIP = "#0F172A"

_vs.SUB_COLOURS += [(r"simple event", C_SIM), (r"favorable|(?<!simple )\bevent\b|event-ን|E-ን", C_FAV),
                    (r"sample space|sample elements?|\bS\b", C_S), (r"equally likely|equal chance", C_EQ)]

VERDICT = {"A": True, "B": False, "C": False, "D": False}
EVEN = (2, 4, 6)

_PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
         5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1)]}


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def die_face(n, s=1.0, stroke=DIM, sw=3):
    box = RoundedRectangle(corner_radius=0.16 * s, width=s, height=s, fill_color=FACE, fill_opacity=1,
                           stroke_color=stroke, stroke_width=sw)
    pips = VGroup(*[Dot([0.27 * s * x, 0.27 * s * y, 0], radius=0.085 * s, color=PIP) for x, y in _PIPS[n]])
    g = VGroup(box, pips)
    g.n = n
    return g


def chip(parts, color, fill=BG, pad=(0.4, 0.26)):
    g = VGroup(*parts).arrange(RIGHT, buff=0.18)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + pad[0], height=g.height + pad[1], stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, g.move_to(box))


def frac(top, bot, ctop, cbot, size):
    a, b = mtx(top, ctop, size), mtx(bot, cbot, size)
    w = max(a.width, b.width) + 0.15
    bar = Line(LEFT * w / 2, RIGHT * w / 2, color=INK, stroke_width=3)
    return VGroup(a.next_to(bar, UP, buff=0.1), bar, b.next_to(bar, DOWN, buff=0.1))


def pulse(m, k=1.12):
    """grow-and-back for a standalone object (a die face, never a word inside a line of text)."""
    return m.animate(rate_func=there_and_back).scale(k)


class Fn:
    """duck-typed tracker for readout(): get_value() of a function."""
    def __init__(self, f):
        self.f = f

    def get_value(self):
        return self.f()


class Q07(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q7"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ layout
    def lay(self):
        if PORTRAIT:
            return dict(hdr=[L["cx"], 4.55, 0], row=[L["cx"], 2.75, 0], fs=0.76, fbuff=0.2, lab_y=3.72,
                        die=np.array([-2.15, 0.35, 0]), dsz=1.35, lamp=np.array([0.95, 0.5, 0]), lr=0.48,
                        low=np.array([L["cx"], -0.4, 0]), mark_dy=-0.95)
        return dict(hdr=[0, 3.25, 0], row=[0.15, 1.4, 0], fs=0.98, fbuff=0.32, lab_y=None,
                    die=np.array([-4.3, -1.35, 0]), dsz=1.5, lamp=np.array([-0.6, -1.2, 0]), lr=0.55,
                    low=np.array([0.15, -1.45, 0]), mark_dy=-1.0)

    def header(self, mob, rt=0.4):
        mob.move_to(self.lay()["hdr"])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ hook: equal chance or ensure? (plain white)
    def beat_hook(self, c):
        faces = VGroup(*[die_face(n, 1.0 if PORTRAIT else 1.25) for n in range(1, 7)])
        if PORTRAIT:
            faces.arrange_in_grid(2, 3, buff=0.35).move_to([L["cx"], 0.9, 0])
            title = VGroup(lat("Favorable outcomes", 46, color=INK, weight=BOLD), mtx("= \\ ?", INK, 56)
                           ).arrange(RIGHT, buff=0.2).move_to([L["cx"], 4.4, 0])
            p1, p2, size = [L["cx"], 3.15, 0], [L["cx"], -1.35, 0], 38
        else:
            faces.arrange(RIGHT, buff=0.4).move_to([0, 0.05, 0])
            title = VGroup(lat("Favorable outcomes", 56, color=INK, weight=BOLD), mtx("= \\ ?", INK, 66)
                           ).arrange(RIGHT, buff=0.25).move_to([0, 3.0, 0])
            p1, p2, size = [-3.3, 1.75, 0], [3.3, -1.75, 0], 44
        fit(title)
        self.sfx("whoosh", -14)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.4, scale=0.6) for f in faces], lag_ratio=0.12),
                  FadeIn(title, shift=DOWN * 0.2), run_time=max(0.8, min(1.6, self.at(c, "እኩል") - c.elapsed)))
        l1 = am("እኩል ዕድል ያላቸው?", size, color=INK, weight=BOLD).move_to(p1)
        l2 = am("event-ን የሚያረጋግጡ?", size, color=INK, weight=BOLD).move_to(p2)
        self.sfx("pop", -12)
        self.play(FadeIn(l1, scale=0.6), Wiggle(faces, scale_value=1.05), run_time=0.5)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -12)
        self.play(FadeIn(l2, scale=0.6), run_time=0.4)
        while c.left() > 1.3:
            self.sfx("whoosh", -16)
            a, b = l1.get_center().copy(), l2.get_center().copy()
            self.play(l1.animate(path_arc=PI * 0.5).move_to(b), l2.animate(path_arc=PI * 0.5).move_to(a), run_time=0.8)
            self.wait(0.15)
        self.tail(c)
        self.hook = VGroup(faces, title, l1, l2)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("favorable outcomes",))
        for g in self.q_hl:
            g.set_color(C_FAV)

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.45))
        c.until(self.at(c, "ተስማሚ"))
        self.play(Circumscribe(self.q_hl, color=C_FAV, buff=0.06), run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    def insure_note(self):
        row = self.opts[0]
        w = self.phrase(row, "insure")
        note = chip([lat("insure", 22, color=C_ACC, weight=BOLD), lat("= ensure", 22, color=INK, weight=BOLD)],
                    C_ACC, pad=(0.3, 0.16))
        note.next_to(row[0], UP, buff=-0.08).align_to(row[0], RIGHT).shift(LEFT * 0.3).set_z_index(12)
        line = Underline(w, color=C_ACC, stroke_width=4, buff=0.04) if len(w) else VGroup()
        return note, line

    def beat_opts(self, c, marks, first):
        for i, mk in zip(range(first, first + 2), marks):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
            if i == 0:
                note, line = self.insure_note()
                self.play(Create(line), FadeIn(note, shift=DOWN * 0.15), run_time=0.5)
                self.ins = VGroup(note, line)
        if first == 2:
            self.opts[3][0].set_stroke(DIM, width=2.5)
        self.tail(c)

    def beat_trap(self, c):
        d = self.opts[3]
        ins = getattr(self, "ins", None)
        self.play(*[self.opts[j].animate.set_opacity(0.4) for j in (0, 1, 2)],
                  *([FadeOut(ins)] if ins is not None else []),
                  d[0].animate.set_stroke(C_BAD, width=4), run_time=c.t(0.06))
        c.until(self.at(c, "እኩል"))
        w = self.phrase(d, "equal chance")
        box = SurroundingRectangle(w, color=C_EQ, buff=0.06, corner_radius=0.06, stroke_width=4) if len(w) else VGroup()
        s = 24 if PORTRAIT else 28
        body = VGroup(lat("equal chance", s, color=C_EQ, weight=BOLD),
                      mtx(r"\Rightarrow\ P(E)=\frac{n(E)}{n(S)}\ ?", INK, s + 8)).arrange(DOWN, buff=0.12)
        ch = chip([body], C_EQ)
        right = d[0].get_right()[0] - 0.15
        free = self.qcard.get_bottom()[1] - L["sub_top"] - 0.1
        if PORTRAIT and free > ch.height + 0.15:
            ch.next_to(self.qcard, DOWN, buff=0.15)
        else:   # over the right ends of the dimmed rows A and B, natural size
            a_, b_ = self.opts[0][0], self.opts[1][0]
            hmax = a_.get_top()[1] - b_.get_bottom()[1] - 0.06
            if ch.height > hmax:
                ch.scale_to_fit_height(hmax)
            ch.move_to([right - ch.width / 2, (a_.get_top()[1] + b_.get_bottom()[1]) / 2, 0])
        ch.set_z_index(12)
        self.sfx("pop", -10)
        self.play(Create(box), FadeIn(ch, shift=LEFT * 0.2), *([w.animate.set_color(C_EQ)] if len(w) else []),
                  run_time=0.6)
        c.until(self.at(c, "ግን"))
        ne = chip([mtx(r"\neq", C_BAD, s + 14), lat("favorable", s, color=C_FAV, weight=BOLD), lat("?", s, weight=BOLD)],
                  C_BAD)
        if PORTRAIT and ch.get_top()[1] < self.qcard.get_bottom()[1]:
            ne.next_to(ch, DOWN, buff=0.1)
        else:   # under the formula chip, over the dimmed row C
            cr = self.opts[2][0]
            if ne.height > cr.height - 0.08:
                ne.scale_to_fit_height(cr.height - 0.08)
            ne.move_to([right - ne.width / 2, cr.get_y(), 0])
        ne.set_z_index(12)
        self.sfx("whoosh", -12)
        self.play(FadeIn(ne, scale=0.7), Wiggle(box), run_time=max(0.4, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the die lab
    def build_row(self):
        k = self.lay()
        faces = VGroup(*[die_face(n, k["fs"]) for n in range(1, 7)]).arrange(RIGHT, buff=k["fbuff"]).move_to(k["row"])
        sbox = SurroundingRectangle(faces, buff=0.22, corner_radius=0.2, color=C_S, stroke_width=4)
        if PORTRAIT:
            slab = VGroup(mtx("S", C_S, 44), lat("sample space", 26, color=C_S, weight=BOLD)).arrange(RIGHT, buff=0.15)
            slab.move_to([sbox.get_left()[0], k["lab_y"], 0], aligned_edge=LEFT)
        else:
            slab = VGroup(mtx("S", C_S, 56), lat("sample space", 24, color=C_S, weight=BOLD)).arrange(DOWN, buff=0.08)
            slab.next_to(sbox, LEFT, buff=0.25)
        self.nS = ValueTracker(0)
        ro = self.readout("n(S)", self.nS, "", decimals=0, color=C_S, size=40 if PORTRAIT else 42)
        if PORTRAIT:
            ro.move_to([sbox.get_right()[0], k["lab_y"], 0], aligned_edge=RIGHT)
        else:
            ro.next_to(sbox, RIGHT, buff=0.25)
        self.faces, self.sbox, self.slab, self.nS_ro = faces, sbox, slab, ro
        return faces

    def roll(self, seq, rt, pos=None, size=None):
        """the big die tumbles through seq and lands on seq[-1] (fast first, slow at the end)."""
        k = self.lay()
        pos = k["die"] if pos is None else pos
        size = k["dsz"] if size is None else size
        old = getattr(self, "big", None)
        if old is not None:
            self.remove(old)
        v = ValueTracker(0)
        n = len(seq)

        def mk():
            x = v.get_value()
            i = min(n - 1, int(x))
            left = 1 - x / (n - 1)
            f = die_face(seq[i], size, stroke=C_ACC, sw=4)
            f.rotate(0.6 * math.sin(2.3 * x) * left)
            return f.move_to(pos + UP * 0.35 * abs(math.sin(PI * x)) * left)
        d = always_redraw(mk)
        self.add(d)
        self.sfx("whoosh", -14)
        self.play(v.animate.set_value(n - 1), run_time=max(0.5, rt), rate_func=rush_from)
        self.remove(d)
        self.big = die_face(seq[-1], size, stroke=C_ACC, sw=4).move_to(pos)
        self.add(self.big)
        return self.big

    def build_lamp(self):
        k = self.lay()
        bulb = Circle(radius=k["lr"], fill_color=LAMP_OFF, fill_opacity=1, stroke_color=DIM, stroke_width=4)
        lab = mtx("E", INK, 44 if PORTRAIT else 50).move_to(bulb).set_z_index(5)
        base = RoundedRectangle(corner_radius=0.06, width=k["lr"] * 0.9, height=0.22, fill_color=DIM, fill_opacity=1,
                                stroke_width=0).next_to(bulb, DOWN, buff=0.02)
        cap = am("E ተፈጸመ?", 26 if PORTRAIT else 28, color=INK, weight=BOLD).next_to(base, DOWN, buff=0.18)
        g = VGroup(bulb, base, lab, cap).move_to(k["lamp"])
        g.bulb = bulb
        self.lamp = g
        return g

    def lamp_set(self, on, rt=0.4):
        b = self.lamp.bulb
        old = getattr(self, "lamp_mark", None)
        m = (check_mark(color=C_FAV, r=0.26) if on else x_mark(color=C_BAD, r=0.26))
        m.next_to(self.lamp.bulb, RIGHT, buff=0.35).set_z_index(6)
        anims = [b.animate.set_fill(C_FAV if on else LAMP_OFF).set_stroke(C_FAV if on else DIM), FadeIn(m, scale=1.4)]
        if old is not None:
            anims.append(FadeOut(old))
        self.sfx("ding" if on else "wrong", -12)
        self.play(*anims, run_time=rt)
        if on:
            self.play(Flash(b, color=C_FAV, line_length=0.25, num_lines=12, flash_radius=b.width / 2 + 0.15), run_time=0.45)
        self.lamp_mark = m

    def beat_die(self, c):
        self.header(VGroup(am("ሙከራ፦", 40, color=C_ACC, weight=BOLD), lat("die", 40, weight=BOLD),
                           am("እንወርውር", 40, weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.4)
        self.roll([3, 5, 1, 6, 2, 4, 5, 2, 6, 1, 3, 6], max(1.0, self.at(c, "ውጤቶቹ") - c.elapsed - 0.1))
        faces = self.build_row()
        c.until(self.at(c, "ከአንድ"))
        self.add(self.nS_ro)
        span = max(1.2, min(2.6, self.at(c, "ይህ ሳምፕል") - c.elapsed - 0.1))
        for i, f in enumerate(faces):
            self.sfx("pop", -16)
            self.play(FadeIn(f, shift=DOWN * 0.3, scale=0.7), self.nS.animate.set_value(i + 1), run_time=span / 6)
        c.until(self.at(c, "ይህ ሳምፕል"))
        self.play(Create(self.sbox), FadeIn(self.slab, shift=RIGHT * 0.2), run_time=max(0.4, min(0.9, c.left(0.6))))
        self.tail(c)

    def mark_even(self, c, markers):
        self.efaces = VGroup()
        for n, mk in zip(EVEN, markers):
            if mk:
                c.until(self.at(c, mk))
            f = self.faces[n - 1]
            self.sfx("pop", -12)
            f[0].set_stroke(C_FAV, width=8)
            self.play(pulse(f, 1.12), Flash(f, color=C_FAV, line_length=0.2, num_lines=10, flash_radius=f.width * 0.7),
                      run_time=0.4)
            self.efaces.add(f)

    def beat_event(self, c):
        k = self.lay()
        self.header(VGroup(lat("Event", 40, color=C_FAV, weight=BOLD), mtx("E", C_FAV, 50), mtx("=", INK, 46),
                           am("ጥንድ ቁጥር (even)", 40, weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.4)
        self.mark_even(c, ("ሁለት", "አራት", "ስድስት"))
        eset = mtx(r"E=\{2,\ 4,\ 6\}", C_FAV, 44 if PORTRAIT else 48)
        if PORTRAIT:
            eset.move_to([L["cx"], k["row"][1] - 1.05, 0])
        else:
            eset.move_to([3.9, -0.6, 0])
        self.play(Write(eset), run_time=0.5)
        self.eset = eset
        c.until(self.at(c, "ክስተቱ ይፈጸማል"))
        self.build_lamp()
        self.play(FadeIn(self.lamp, scale=0.8), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    def beat_roll(self, c, tt=False):
        if not hasattr(self, "lamp") or self.lamp not in self.mobjects:
            self.build_lamp()
            self.play(FadeIn(self.lamp, scale=0.8), run_time=0.35)
        self.roll([1, 5, 3, 6, 2, 5, 1, 4], max(0.9, min(1.6, self.at(c, "ክስተቱ ተፈጸመ") - c.elapsed - 0.5)))
        self.play(pulse(self.faces[3], 1.15), run_time=0.35)
        c.until(self.at(c, "ክስተቱ ተፈጸመ"))
        self.lamp_set(True)
        c.until(self.at(c, "ሶስት") - 1.1)
        self.roll([6, 2, 5, 4, 1, 3], 1.1)
        self.play(pulse(self.faces[2], 1.15), run_time=0.3)
        c.until(self.at(c, "አልተፈጸመም"))
        self.lamp_set(False, rt=max(0.3, min(0.5, c.left(0.6))))
        self.tail(c)

    def test_each(self, rt):
        """every outcome in turn: does it make E happen? ✓ for 2, 4, 6 (live n(E)), ✗ for 1, 3, 5."""
        k = self.lay()
        self.nE = ValueTracker(0)
        ro = self.readout("n(E)", self.nE, "", decimals=0, color=C_FAV, size=40 if PORTRAIT else 44)
        self.marks = VGroup()
        for f in self.faces:
            ok = f.n in EVEN
            m = (check_mark(color=C_FAV, r=0.2) if ok else x_mark(color=DIM, r=0.18))
            m.move_to(f.get_center() + UP * k["mark_dy"] * (0.98 if PORTRAIT else 1.0)).set_z_index(6)
            self.marks.add(m)
        return ro

    def beat_favdef(self, c):
        k = self.lay()
        self.header(VGroup(lat("favorable outcomes", 38, color=C_FAV, weight=BOLD), mtx("=", INK, 44),
                           am("E-ን የሚያረጋግጡ", 38, weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.4)
        lm = getattr(self, "lamp_mark", None)
        self.drop(self.big, lm, self.eset, rt=0.3)
        self.big = None
        self.lamp.bulb.set_fill(LAMP_OFF).set_stroke(DIM)
        ro = self.test_each(0)
        if PORTRAIT:
            ro.move_to([L["cx"] + 1.6, 0.5, 0])
            self.lamp.generate_target()
            self.lamp.target.move_to([L["cx"] - 1.2, 0.5, 0])
        else:
            ro.move_to([3.6, -1.2, 0])
            self.lamp.generate_target()
            self.lamp.target.move_to([-0.2, -1.4, 0])
        self.play(MoveToTarget(self.lamp), FadeIn(ro), run_time=0.4)
        c.until(self.at(c, "ክስተቱ"))
        span = max(2.4, min(4.2, self.at(c, "እዚህ") - c.elapsed - 0.1))
        for f, m in zip(self.faces, self.marks):
            ok = f.n in EVEN
            b = self.lamp.bulb
            self.play(pulse(f, 1.12),
                      b.animate.set_fill(C_FAV if ok else LAMP_OFF).set_stroke(C_FAV if ok else DIM),
                      FadeIn(m, scale=1.4), *([self.nE.animate.set_value(self.nE.get_value() + 1)] if ok else []),
                      run_time=span / 6)
            if ok:
                self.sfx("ding", -16)
        self.play(self.lamp.bulb.animate.set_fill(LAMP_OFF).set_stroke(DIM), run_time=0.2)
        c.until(self.at(c, "እዚህ"))
        fav = VGroup(*[self.faces[n - 1].copy() for n in EVEN])
        lab = lat("favorable", 30, color=C_FAV, weight=BOLD)
        tgt = VGroup(*[die_face(n, k["fs"] * 0.9, stroke=C_FAV, sw=8) for n in EVEN]).arrange(RIGHT, buff=0.22)
        grp = VGroup(lab, tgt).arrange(DOWN, buff=0.2)
        if PORTRAIT:
            grp.move_to([L["cx"], -1.35, 0])
        else:
            grp.move_to([-4.2, -1.45, 0])
        fbox = SurroundingRectangle(grp, buff=0.22, corner_radius=0.18, color=C_FAV, stroke_width=4)
        self.play(*[Transform(a, b) for a, b in zip(fav, tgt)], Create(fbox), FadeIn(lab),
                  run_time=max(0.5, min(1.0, c.left(0.5))))
        self.favbox = VGroup(fbox, lab, fav)
        self.nE_ro = ro
        self.tail(c)

    # ------------------------------------------------------------------ P(E) = 3/6 with a probability bar
    def beat_formula(self, c):
        self.drop(self.lamp, self.favbox, getattr(self, "nE_ro", None), rt=0.3)
        self.nE_ro = None
        s = 44 if PORTRAIT else 50
        p = mtx("P(E)", C_FAV, s)
        f1 = frac("n(E)", "n(S)", C_FAV, C_S, s)
        f2 = frac("3", "6", C_FAV, C_S, s)
        f3 = frac("1", "2", INK, INK, s)
        eqs = [mtx("=", INK, s) for _ in range(3)]
        row = VGroup(p, eqs[0], f1, eqs[1], f2, eqs[2], f3).arrange(RIGHT, buff=0.22)
        if PORTRAIT:
            row.move_to([L["cx"], 0.6, 0])
        else:
            row.move_to([-2.4, -1.35, 0])
        fit(row, L["max_w"] - 0.2)
        # probability bar 0 … 1
        W = 5.4 if PORTRAIT else 4.2
        pv = ValueTracker(0)
        frame = Rectangle(width=W, height=0.42, stroke_color=INK, stroke_width=3)
        if PORTRAIT:
            frame.move_to([L["cx"], -1.15, 0])
        else:
            frame.move_to([4.15, -1.0, 0])
        fill = always_redraw(lambda: Rectangle(width=max(0.001, W * pv.get_value()), height=0.42, stroke_width=0,
                                               fill_color=C_FAV, fill_opacity=0.85
                                               ).align_to(frame, LEFT).set_y(frame.get_y()))
        ticks = VGroup()
        for x, t in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
            p0 = frame.get_left() + RIGHT * W * x + DOWN * 0.21
            tk = Line(p0, p0 + DOWN * 0.16, color=INK, stroke_width=3)
            ticks.add(VGroup(tk, mtx(t, DIM, 28).next_to(tk, DOWN, buff=0.08)))
        ro = self.readout("P(E)", pv, "", decimals=2, color=C_FAV, size=38 if PORTRAIT else 40)
        ro.next_to(frame, UP, buff=0.25)
        c.until(self.at(c, "ተስማሚ") - 0.2)
        self.play(Write(p), FadeIn(eqs[0]), run_time=0.4)
        self.play(FadeIn(f1[0], shift=DOWN * 0.2), Create(f1[1]), run_time=0.5)
        c.until(self.at(c, "በጠቅላላ"))
        self.play(FadeIn(f1[2], shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ሶስት በስድስት"))
        self.add(fill)
        self.play(FadeIn(eqs[1]), FadeIn(f2), FadeIn(frame), FadeIn(ticks), FadeIn(ro), run_time=0.5)
        self.play(pv.animate.set_value(0.5), run_time=1.0)
        c.until(self.at(c, "ማለትም"))
        self.sfx("ding", -12)
        self.play(FadeIn(eqs[2]), FadeIn(f3, scale=1.3), run_time=max(0.3, min(0.6, c.left(0.5))))
        self.form = VGroup(row, frame, ticks)
        self.form_live = (fill, ro)
        self.tail(c)

    # ------------------------------------------------------------------ equally likely: 1/6 each, pie
    def sixths(self):
        tags = VGroup()
        for f in self.faces:
            t = mtx(r"\frac{1}{6}", C_EQ, 36 if PORTRAIT else 40)
            t.move_to(f.get_center() + UP * self.lay()["mark_dy"])
            tags.add(t)
        return tags

    def pie(self, r, centre):
        sec = VGroup()
        labs = VGroup()
        for i in range(6):
            a0 = PI / 2 - i * TAU / 6
            s = Sector(radius=r, angle=-TAU / 6, start_angle=a0, fill_color=C_EQ, fill_opacity=0.25,
                       stroke_color=C_EQ, stroke_width=3).move_arc_center_to(centre)
            mid = a0 - TAU / 12
            lab = lat(str(i + 1), 26, color=INK, weight=BOLD).move_to(centre + 0.62 * r * np.array([math.cos(mid), math.sin(mid), 0]))
            sec.add(s)
            labs.add(lab)
        return sec, labs

    def beat_equal(self, c, tt=False):
        k = self.lay()
        self.header(VGroup(lat("equally likely", 40, color=C_EQ, weight=BOLD), mtx(r"\neq", INK, 46),
                           lat("favorable", 40, color=C_FAV, weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.4)
        out = [getattr(self, "form", None), getattr(self, "marks", None), getattr(self, "nE_ro", None)]
        live = getattr(self, "form_live", None)
        if live:
            out += list(live)
        self.drop(*out, rt=0.3)
        tags = self.sixths()
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tags], lag_ratio=0.12), run_time=0.9)
        r = 1.25 if PORTRAIT else 1.2
        centre = np.array([L["cx"] - 1.45, -0.55, 0]) if PORTRAIT else np.array([-3.4, -1.45, 0])
        sec, labs = self.pie(r, centre)
        s = 28 if PORTRAIT else 32
        t1 = VGroup(lat("equally likely", s, color=C_EQ, weight=BOLD), am("→ ሁሉም", s, weight=BOLD),
                    mtx(r"\tfrac16", C_EQ, s + 10)).arrange(RIGHT, buff=0.15)
        t2 = VGroup(lat("favorable", s, color=C_FAV, weight=BOLD), am("→ 3ቱ ብቻ", s, weight=BOLD)).arrange(RIGHT, buff=0.15)
        txt = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if PORTRAIT:
            VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            txt.scale_to_fit_width(min(txt.width, 3.1)).next_to(sec, RIGHT, buff=0.3)
        else:
            txt.next_to(sec, RIGHT, buff=0.8)
        c.until(self.at(c, "ስድስቱም"))
        self.play(LaggedStart(*[DrawBorderThenFill(x) for x in sec], lag_ratio=0.1), FadeIn(labs), run_time=0.9)
        self.play(FadeIn(t1, shift=RIGHT * 0.2), run_time=0.4)
        c.until(self.at(c, "ተስማሚዎቹ"))
        self.sfx("pop", -10)
        self.play(*[sec[n - 1].animate.set_fill(C_FAV, opacity=0.9).set_stroke(C_FAV) for n in EVEN],
                  *[self.faces[n - 1].animate.set_opacity(0.3) for n in (1, 3, 5)],
                  *[tags[n - 1].animate.set_opacity(0.3) for n in (1, 3, 5)],
                  FadeIn(t2, shift=RIGHT * 0.2), run_time=max(0.5, min(0.9, c.left(0.5))))
        self.eq_objs = VGroup(tags, sec, labs, txt)
        self.tail(c)

    # ------------------------------------------------------------------ sample space vs simple event
    def beat_allone(self, c):
        self.header(VGroup(lat("sample space", 40, color=C_S, weight=BOLD), am("እና", 38, weight=BOLD),
                           lat("simple event", 40, color=C_SIM, weight=BOLD)).arrange(RIGHT, buff=0.25), rt=0.4)
        self.drop(self.eq_objs, rt=0.3)
        for n in (1, 3, 5):
            self.faces[n - 1].set_opacity(1)
        for f in self.faces:
            f[0].set_stroke(DIM, width=3)
        s = 28 if PORTRAIT else 32
        p1 = chip([am("ሁሉም ውጤቶች", s, weight=BOLD), mtx(r"=", INK, s + 8), mtx("S", C_S, s + 14),
                   lat("(sample space)", s - 4, color=C_S, weight=BOLD)], C_S)
        five = die_face(5, self.lay()["fs"] * 0.95, stroke=C_SIM, sw=6)
        p2 = chip([am("አንድ ውጤት ብቻ", s, weight=BOLD), mtx(r"\{5\}", C_SIM, s + 12), mtx("=", INK, s + 8),
                   lat("simple event", s, color=C_SIM, weight=BOLD)], C_SIM)
        if PORTRAIT:
            p1.scale_to_fit_width(min(p1.width, L["max_w"]))
            p2.scale_to_fit_width(min(p2.width, L["max_w"]))
            p1.move_to([L["cx"], 1.2, 0])
            five.move_to([L["cx"], -0.05, 0])
            p2.move_to([L["cx"], -1.3, 0])
        else:
            p1.move_to([0.15, -0.35, 0])
            five.move_to([-4.6, -1.75, 0])
            p2.next_to(five, RIGHT, buff=0.45)
        c.until(self.at(c, "ሳምፕል"))
        self.sfx("whoosh", -12)
        self.play(self.sbox.animate.set_stroke(width=9), Circumscribe(self.sbox, color=C_S, buff=0.12),
                  FadeIn(p1, shift=UP * 0.2), run_time=0.9)
        self.play(self.sbox.animate.set_stroke(width=4), run_time=0.3)
        c.until(self.at(c, "አንድ ውጤት"))
        src = self.faces[4].copy()
        self.play(*[self.faces[j].animate.set_opacity(0.3) for j in (0, 1, 2, 3, 5)], run_time=0.3)
        self.play(Transform(src, five), run_time=0.7)
        c.until(self.at(c, "ቀላል"))
        self.sfx("pop", -10)
        self.play(FadeIn(p2, shift=RIGHT * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ answer helpers
    def reset_rows(self):
        for row in self.opts:   # undo the trap's dimming / outlines / colouring
            row.set_opacity(1)
            row[0].set_stroke(DIM, width=2.5)
        w = self.phrase(self.opts[3], "equal chance")
        if len(w):
            w.set_color(INK)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = am("1. መጀመሪያ event-ን ለዩ (E = ጥንድ ቁጥር)", 34, weight=BOLD, t2c={"event": C_FAV, "E =": C_FAV})
        l2 = am("2. E-ን የሚያረጋግጡትን ውጤቶች ቁጠሩ", 34, weight=BOLD, t2c={"E-ን": C_FAV})
        l3 = VGroup(mtx(r"\Rightarrow", INK, 42), lat("favorable", 36, color=C_FAV, weight=BOLD),
                    mtx(r"=\{2,\ 4,\ 6\}", C_FAV, 42)).arrange(RIGHT, buff=0.2)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        c.until(self.at(c, "መጀመሪያ"))
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "የሚያረጋግጡት") - 0.4)
        self.sfx("pop", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "ተስማሚ"))
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_FAV), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)


def why_chips():
    s = 22 if PORTRAIT else 24
    return {"B": [lat("sample space", s, color=C_S, weight=BOLD)],
            "C": [lat("simple event", s, color=C_SIM, weight=BOLD)],
            "D": [lat("equally likely", s, color=C_EQ, weight=BOLD)]}


# =============================================================== YouTube 16:9
class YouTube(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.beat_q1(c)
        with self.cue("optAB", subtitle=False) as c:   # the options are on screen; a 2-line caption would cover them
            self.beat_opts(c, ("ኤ፣", "ቢ፣"), 0)
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, ("ሲ፣", "ዲ፣"), 2)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("die") as c:
            self.clear(c.t(0.05))
            self.beat_die(c)
        with self.cue("event") as c:
            self.beat_event(c)
        with self.cue("roll") as c:
            self.beat_roll(c)
        with self.cue("favdef") as c:
            self.beat_favdef(c)
        with self.cue("formula") as c:
            self.beat_formula(c)
        with self.cue("equal") as c:
            self.beat_equal(c)
        with self.cue("allone") as c:
            self.beat_allone(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, why_chips(), cover=0.6)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["favorable → E-ን ያረጋግጣሉ",
                                "sample space → ሁሉም ውጤቶች",
                                "equally likely → የሁሉም ባህሪ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 8, "logarithm · √48")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q07):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.play(Write(self.q_stem), run_time=c.t(0.25))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Circumscribe(self.q_hl, color=C_FAV, buff=0.06), run_time=max(0.3, c.left(0.6)))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_die") as c:
            self.clear(c.t(0.04))
            self.header(VGroup(lat("die", 40, weight=BOLD), am("እንወርውር", 40, weight=BOLD)).arrange(RIGHT, buff=0.2), rt=0.3)
            faces = self.build_row()
            self.roll([3, 5, 1, 6, 2, 4, 5], 0.9)
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.3, scale=0.7) for f in faces], lag_ratio=0.12),
                      Create(self.sbox), FadeIn(self.slab), run_time=1.0)
            self.nS.set_value(6)
            self.add(self.nS_ro)
            self.mark_even(c, ("ሁለት", "አራት", "ስድስት"))
            self.tail(c)
        with self.cue("roll") as c:
            self.beat_roll(c)
        with self.cue("tt_equal") as c:
            self.drop(self.big, getattr(self, "lamp_mark", None), self.lamp, rt=0.25)
            tags = self.sixths()
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tags], lag_ratio=0.1), run_time=0.8)
            self.nE = ValueTracker(0)
            ro = self.readout("n(E)", self.nE, "", decimals=0, color=C_FAV, size=46).move_to([L["cx"], 0.2, 0])
            lab = VGroup(lat("favorable", 40, color=C_FAV, weight=BOLD), am("= E-ን የሚያረጋግጡ", 34, weight=BOLD)
                         ).arrange(DOWN, buff=0.15).move_to([L["cx"], -1.2, 0])
            c.until(self.at(c, "ተስማሚዎቹ"))
            self.add(ro)
            self.play(*[self.faces[n - 1].animate.set_opacity(0.3) for n in (1, 3, 5)],
                      *[tags[n - 1].animate.set_opacity(0.3) for n in (1, 3, 5)], run_time=0.4)
            for n in EVEN:
                self.sfx("ding", -16)
                self.play(pulse(self.faces[n - 1], 1.15),
                          self.nE.animate.set_value(self.nE.get_value() + 1), run_time=0.35)
            self.play(FadeIn(lab, shift=UP * 0.2), run_time=max(0.3, min(0.6, c.left(0.6))))
            self.tail(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 8", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
