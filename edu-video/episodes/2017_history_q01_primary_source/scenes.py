"""2017 E.C. History · Question 1 — which one is a primary source? (answer C, eyewitness accounts; no key supplied)

The lab is a timeline. One event (the Battle of Adwa, 1888 E.C.) on the left; "today" (2017 E.C.) on the right.
Four lanes, one colour each, show how each option reaches a historian:
    C eyewitness  (green)  : a person AT the event → one straight arrow, 0 hand-offs        → PRIMARY
    A oral trad.  (orange) : grandparent → child → grandchild … 5 generations, story drifts → passed down
    B history book(blue)   : written much later from the other sources                      → SECONDARY
    D novel       (pink)   : invented in the author's head, the link to the event is cut     → FICTION
Demo numbers: 1888 → 2017 E.C. ≈ 129 years ≈ 5 generations (~25 years each).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]

C_EYE = C_GOOD          # eyewitness / primary — green
C_ORAL = "#FB923C"      # oral tradition — orange
C_BOOK = C_VX           # history book / secondary — blue
C_NOVEL = "#F472B6"     # novel / fiction — pink
C_EVENT = C_ACC         # the event — gold
SKIN = "#C68642"

if PORTRAIT:
    M = dict(xl=-3.35, xr=2.8, axis=5.0, lanes=(3.3, 1.45, -0.4, -2.2), s=0.85, f=26, lblf=22, tagf=19, dy=0.78,
             names=("Eyewitness", "Oral tradition", "History book", "Novel"), hops="hops:",
             first="first-hand", later="much later", inv="invented", oral_end=0.75, xn=2.0)
else:
    M = dict(xl=-6.5, xr=6.5, axis=3.3, lanes=(1.95, 0.5, -0.95, -2.35), s=0.95, f=28, lblf=27, tagf=21, dy=0.72,
             names=("Eyewitness account", "Oral tradition", "History book", "Novel"), hops="hand-offs:",
             first="የመጀመሪያ እጅ · first-hand", later="ብዙ ቆይቶ · much later", inv="በምናብ · invented", oral_end=0.35, xn=5.4)
X0 = M["xl"] + 0.35            # the event column
XT = M["xr"] - 0.3             # "today"
LANE_LBL_DY = M["dy"]          # label row sits above each lane's content


# ------------------------------------------------------------------ little icons
def person(color, s=1.0, hair=None):
    head = Circle(radius=0.17, fill_color=SKIN, fill_opacity=1, stroke_color=BG, stroke_width=2)
    body = RoundedRectangle(corner_radius=0.14, width=0.46, height=0.42, fill_color=color, fill_opacity=1,
                            stroke_color=BG, stroke_width=2).next_to(head, DOWN, buff=0.03)
    g = VGroup(body, head)
    if hair:
        cap = Arc(radius=0.17, start_angle=0, angle=PI, color=hair, stroke_width=6).move_to(head.get_top() + DOWN * 0.06)
        g.add(cap)
    return g.scale(s)


def eye_icon(s=1.0, color=WHITE):
    lid = VGroup(ArcBetweenPoints(LEFT * 0.3, RIGHT * 0.3, angle=-1.6), ArcBetweenPoints(LEFT * 0.3, RIGHT * 0.3, angle=1.6))
    lid.set_stroke(color, 4)
    iris = Circle(radius=0.1, fill_color="#0EA5E9", fill_opacity=1, stroke_width=0)
    return VGroup(lid, iris, Dot(radius=0.04, color=BG)).scale(s)


def note_icon(color, s=1.0):
    paper = Rectangle(width=0.52, height=0.66, fill_color="#FAF7EE", fill_opacity=1, stroke_color=color, stroke_width=4)
    lines = VGroup(*[Line(LEFT * 0.16, RIGHT * 0.16, color="#64748B", stroke_width=3).shift(UP * (0.16 - 0.11 * i))
                     for i in range(4)]).move_to(paper)
    return VGroup(paper, lines).scale(s)


def book_icon(color, s=1.0):
    l = Polygon([-0.42, -0.25, 0], [0, -0.32, 0], [0, 0.3, 0], [-0.42, 0.37, 0], fill_color=color, fill_opacity=1,
                stroke_color=WHITE, stroke_width=2.5)
    r = l.copy().flip(UP, about_point=ORIGIN)
    pg = VGroup(*[Line([-0.33, 0.22 - 0.12 * i, 0], [-0.08, 0.18 - 0.12 * i, 0], stroke_width=2.5, color=WHITE)
                  for i in range(4)])
    return VGroup(l, r, pg, pg.copy().flip(UP, about_point=ORIGIN)).scale(s)


def cloud_icon(color, s=1.0):
    puffs = VGroup(*[Circle(radius=r, fill_color=color, fill_opacity=0.9, stroke_width=0).move_to([x, y, 0])
                     for x, y, r in ((-0.25, 0, 0.2), (0, 0.1, 0.26), (0.27, 0, 0.2), (0, -0.08, 0.2))])
    dots = VGroup(*[Circle(radius=r, fill_color=color, fill_opacity=0.9, stroke_width=0).move_to([x, y, 0])
                    for x, y, r in ((-0.35, -0.38, 0.07), (-0.45, -0.55, 0.045))])
    return VGroup(puffs, dots).scale(s)


def bubble(s=1.0, star_color=C_EVENT):
    box = RoundedRectangle(corner_radius=0.14, width=0.6, height=0.42, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    tail = Polygon([-0.12, -0.2, 0], [0.04, -0.2, 0], [-0.16, -0.36, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0)
    star = Star(5, outer_radius=0.15, fill_color=star_color, fill_opacity=1, stroke_width=0).move_to(box)
    return VGroup(box, tail, star).scale(s)


def tag(text, color, size):
    t = lat(text, size, color=BG, weight=BOLD)
    return VGroup(RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.18, fill_color=color,
                                   fill_opacity=1, stroke_width=0), t)


def x_icon(r=0.22):
    return x_mark(r=r)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # -------------------------------------------------------------- shared helpers
    def at_fracs(self, c, cid, n_skip=0):
        """start times of each '።'-sentence of a cue, proportional to its characters (robust to TTS pauses)."""
        parts = [p for p in SCRIPT["cues"][cid]["tts"].split("።") if p.strip()]
        tot = sum(len(p) for p in parts)
        acc, out = 0, []
        for p in parts:
            out.append(c.dur * acc / tot)
            acc += len(p)
        return out[n_skip:]

    # -------------------------------------------------------------- hook
    def beat_hook(self, c, f=1.0):
        cy = -0.2 if not PORTRAIT else 0.3
        gp = person("#6B7280", 2.6, hair="#E5E7EB").move_to(L["cx"] * RIGHT + LEFT * 1.6 + UP * cy)
        kid = person(C_ORAL, 1.9).move_to(L["cx"] * RIGHT + RIGHT * 1.6 + UP * (cy - 0.25))
        b = bubble(2.0).next_to(gp, UR, buff=0.0).shift(LEFT * 0.4)
        title = VGroup(lat("PRIMARY SOURCE", 54 if not PORTRAIT else 44, weight=BOLD, color=C_EYE),
                       lat("?", 80, weight=BOLD, color=C_ACC)).arrange(RIGHT, buff=0.3)
        title.to_edge(UP, buff=1.0 if not PORTRAIT else 1.7).set_x(L["cx"])
        self.sfx("whoosh", -8)
        self.play(FadeIn(gp, shift=RIGHT * 0.3), FadeIn(kid, shift=LEFT * 0.3), run_time=c.t(0.2 * f))
        self.play(GrowFromPoint(b, gp.get_top()), run_time=c.t(0.2 * f))
        self.play(b.animate.move_to(kid.get_top() + UP * 0.5), run_time=c.t(0.25 * f), rate_func=smooth)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.15 * f))
        self.hook = VGroup(gp, kid, b, title)

    def beat_hook2(self, c, f=1.0):
        prim = tag("PRIMARY", C_EYE, 34)
        sec = tag("SECONDARY", C_BOOK, 34)
        vs = am("ወይስ", 36, color=C_ACC)
        row = VGroup(prim, vs, sec).arrange(RIGHT, buff=0.35)
        if PORTRAIT:
            row.scale_to_fit_width(min(row.width, L["max_w"] - 0.4))
        row.next_to(self.hook, DOWN, buff=0.4).set_x(L["cx"])
        self.sfx("pop", -8)
        self.play(FadeIn(prim, shift=UP * 0.3), run_time=c.t(0.15 * f))
        self.play(FadeIn(vs), FadeIn(sec, shift=UP * 0.3), run_time=c.t(0.15 * f))
        self.play(Wiggle(self.hook[3][1]), run_time=c.left(0.6))
        self.hook.add(row)

    # -------------------------------------------------------------- question
    def beat_opts(self, c):
        starts = self.at_fracs(c, "opts")
        for i, row in enumerate(self.opts):
            c.until(starts[i] - 0.1)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        u = Underline(A[2], color=C_ACC, stroke_width=5, buff=0.04)
        q = lat("?", 40, color=C_ACC, weight=BOLD).move_to(A[0].get_right() + LEFT * 0.45)
        old = lat("“old = primary”", 26, color=C_ORAL, weight=BOLD).next_to(A[2], RIGHT, buff=0.5)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), A[2].animate.set_color(C_ACC), Create(u), run_time=c.t(0.15))
        self.play(FadeIn(old, shift=LEFT * 0.2), run_time=c.t(0.2))
        c.until(self.at_fracs(c, "trap")[-1])
        self.play(FadeIn(q, scale=0.4), Wiggle(A[2]), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("የጊዜ መስመር", 66, weight=BOLD, color=C_ACCENT)
        sub = lat("one event · four kinds of source", 30, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # -------------------------------------------------------------- the timeline lab
    def lane_label(self, i, letter, text, color):
        y = M["lanes"][i] + LANE_LBL_DY
        t = VGroup(lat(letter, M["lblf"] + 2, color=color, weight=BOLD), lat(text, M["lblf"], color=color))
        t.arrange(RIGHT, buff=0.15).move_to([X0 + 0.3, y, 0], aligned_edge=LEFT)
        return t

    def lane_tag(self, i, text, color):
        return tag(text, color, M["tagf"] - (2 if PORTRAIT else 0)).move_to([M["xr"], M["lanes"][i] + LANE_LBL_DY, 0], aligned_edge=RIGHT)

    def hand_offs(self, i, color, value_fn):
        """live readout 'hand-offs: n' on the lane's label row, left of where its tag will go."""
        lbl = lat(M["hops"], M["tagf"] + 2, color=DIM)
        num = Integer(0, font_size=M["tagf"] * 1.9, color=color)
        g = VGroup(lbl, num)
        x_right = M["xr"] - (2.9 if not PORTRAIT else 2.4)
        lbl.move_to([x_right, M["lanes"][i] + LANE_LBL_DY, 0], aligned_edge=RIGHT)
        num.add_updater(lambda m: m.set_value(value_fn()).next_to(lbl, RIGHT, buff=0.12))
        num.update()
        return g

    def build_axis(self, c, frac=0.35, quick=False):
        s = M["s"]
        y = M["axis"]
        axis = Arrow([M["xl"], y, 0], [M["xr"], y, 0], buff=0, color=DIM, stroke_width=4, tip_length=0.2)
        star = Star(5, outer_radius=0.32 * s / 0.72, fill_color=C_EVENT, fill_opacity=1, stroke_color=WHITE,
                    stroke_width=2).move_to([X0, y, 0]).set_z_index(5)
        ev = VGroup(am("ዓድዋ", M["f"] + 2, color=C_EVENT, weight=BOLD), lat("1888", M["f"], color=C_EVENT))
        ev.arrange(RIGHT, buff=0.12).next_to(star, UR, buff=0.05).shift(DOWN * 0.12)
        today = VGroup(am("ዛሬ", M["f"], color=INK), lat("2017", M["f"], color=INK)).arrange(RIGHT, buff=0.12)
        today.next_to([XT, y, 0], UP, buff=0.15).align_to([M["xr"], 0, 0], RIGHT)
        tick = Line([XT, y - 0.12, 0], [XT, y + 0.12, 0], color=INK, stroke_width=4)
        col = DashedLine([X0, y, 0], [X0, M["lanes"][-1] - 0.45, 0], color=C_EVENT, stroke_width=3, dash_length=0.1)
        col.set_opacity(0.6)
        self.axis = VGroup(axis, tick, today, col, ev, star)
        if quick:
            self.play(FadeIn(self.axis), run_time=c.t(0.1))
            return
        self.play(GrowArrow(axis), run_time=c.t(frac * 0.4))
        self.sfx("pop", -8)
        self.play(DrawBorderThenFill(star), FadeIn(ev, shift=DOWN * 0.2), run_time=c.t(frac * 0.35))
        self.play(FadeIn(tick), FadeIn(today), run_time=c.t(frac * 0.25))

    def beat_event(self, c):
        self.build_axis(c)
        c.until(self.at_fracs(c, "event")[-1] - 0.1)
        self.play(Create(self.axis[3]), Flash(self.axis[5], color=C_EVENT, line_length=0.3), run_time=c.t(0.15))
        self.play(Indicate(self.axis[4], color=C_EVENT), run_time=c.left(0.6))

    def beat_eye(self, c, f=1.0):
        s, y = M["s"], M["lanes"][0]
        lbl = self.lane_label(0, "C", M["names"][0], C_EYE)
        p = person(C_EYE, s).move_to([X0 + 0.55 * s / 0.72, y, 0])
        eye = eye_icon(0.5 * s / 0.72).next_to(p[1], RIGHT, buff=0.04)
        note = note_icon(C_EYE, s).move_to([X0 + 2.3 * s / 0.72, y, 0])
        arr = Arrow(p.get_right() + DOWN * 0.1, note.get_left(), buff=0.06, color=C_EYE, stroke_width=8,
                    max_tip_length_to_length_ratio=0.25)
        ho = self.hand_offs(0, C_EYE, lambda: 0)
        tg = self.lane_tag(0, "PRIMARY", C_EYE)
        sub = am(M["first"], M["tagf"] + 2, color=C_EYE).next_to(note, RIGHT, buff=0.3)
        self.play(FadeIn(lbl, shift=RIGHT * 0.2), FadeIn(p, scale=0.6), run_time=c.t(0.15 * f))
        self.play(FadeIn(eye, scale=0.4), run_time=c.t(0.1 * f))
        self.play(GrowArrow(arr), run_time=c.t(0.15 * f))
        self.play(FadeIn(note, shift=RIGHT * 0.2), run_time=c.t(0.1 * f))
        c.until(self.at_fracs(c, c.id)[-1] - 0.1)
        self.sfx("ding", -10)
        self.play(FadeIn(ho), FadeIn(sub, shift=LEFT * 0.2), run_time=c.t(0.12))
        self.play(FadeIn(tg, scale=0.6), Indicate(arr, color=WHITE), run_time=c.left(0.7))
        self.eye_lane = VGroup(lbl, p, eye, note, arr, ho, tg, sub)
        self.eye_note = note

    def beat_oral(self, c, fast=False):
        s, y = M["s"], M["lanes"][1]
        lbl = self.lane_label(1, "A", M["names"][1], C_ORAL)
        n = 5
        xs = np.linspace(X0 + 0.55 * s / 0.72, XT - M["oral_end"], n)
        hairs = ("#E5E7EB", "#9CA3AF", None, None, None)
        sizes = (1.0, 0.97, 0.94, 0.9, 0.85)
        people = VGroup(*[person(C_ORAL, s * sizes[k], hair=hairs[k]).move_to([xs[k], y - 0.05, 0]) for k in range(n)])
        gen = VGroup(*[lat(f"{k + 1}", M["tagf"], color=DIM).next_to(people[k], DOWN, buff=0.04) for k in range(n)])
        hops = ValueTracker(0)
        ho = self.hand_offs(1, C_ORAL, lambda: int(round(hops.get_value())))
        b = bubble(0.55 * s / 0.72).next_to(people[0][1], RIGHT, buff=0.04)
        self.play(FadeIn(lbl, shift=RIGHT * 0.2), LaggedStart(*[FadeIn(pp, scale=0.6) for pp in people], lag_ratio=0.25),
                  run_time=c.t(0.2 if not fast else 0.1))
        self.play(FadeIn(gen), FadeIn(ho), GrowFromPoint(b, people[0].get_top()), run_time=c.t(0.08 if not fast else 0.05))
        drift = [C_EVENT, "#FDE047", "#FDBA74", "#FCA5A5", "#D1D5DB"]
        per = c.t(0.11 if not fast else 0.06)
        for k in range(1, n):
            dest = people[k][1].get_right() + RIGHT * (0.04 + b.width / 2)
            path = ArcBetweenPoints(b.get_center(), dest, angle=-1.0)
            self.sfx("pop", -16)
            self.play(MoveAlongPath(b, path), hops.animate.set_value(k), run_time=per, rate_func=smooth)
            b[2].set_fill(drift[k]).rotate(0.6)
        chain = VGroup(*[Arrow(people[k].get_right(), people[k + 1].get_left(), buff=0.08, color=C_ORAL, stroke_width=4,
                               max_tip_length_to_length_ratio=0.25) for k in range(n - 1)])
        self.play(LaggedStart(*[GrowArrow(a) for a in chain], lag_ratio=0.2), run_time=c.t(0.08 if not fast else 0.05))
        tg = self.lane_tag(1, "passed down", C_ORAL)
        self.sfx("ding", -12)
        q = lat("changed?", M["tagf"], color=C_ORAL, weight=BOLD).next_to(people[-1][1], LEFT, buff=0.25)
        if PORTRAIT:   # no room beside the last person; the drifting star colour carries the idea
            q.set_opacity(0)
        self.play(FadeIn(tg, scale=0.6), FadeIn(q), Wiggle(b), run_time=c.left(0.6) if not fast else c.t(0.05))
        self.oral_lane = VGroup(lbl, people, gen, ho, b, chain, tg, q)
        self.oral_people, self.oral_bubble = people, b

    def beat_book(self, c, fast=False):
        s, y = M["s"], M["lanes"][2]
        lbl = self.lane_label(2, "B", M["names"][2], C_BOOK)
        bk = book_icon(C_BOOK, s * 1.1).move_to([XT - 0.5, y - 0.05, 0])
        hist = person(C_BOOK, s * 0.9).next_to(bk, LEFT, buff=0.15)
        later = am(M["later"], M["tagf"] + 2, color=C_BOOK).next_to(hist, LEFT, buff=0.35)
        src1 = self.eye_note.copy().set_z_index(9)
        src2 = self.oral_bubble.copy().set_z_index(9)
        tg = self.lane_tag(2, "SECONDARY", C_BOOK)
        self.play(FadeIn(lbl, shift=RIGHT * 0.2), FadeIn(hist, scale=0.6), FadeIn(bk, scale=0.6),
                  run_time=c.t(0.15 if not fast else 0.05))
        self.play(FadeIn(later, shift=LEFT * 0.2), run_time=c.t(0.1 if not fast else 0.04))
        if not fast:
            c.until(self.at_fracs(c, "book")[0] + c.dur * 0.35)
        self.play(src1.animate.scale(0.5).move_to(bk), src2.animate.scale(0.5).move_to(bk),
                  run_time=c.t(0.2 if not fast else 0.06), rate_func=smooth)
        self.play(FadeOut(src1, scale=0.3), FadeOut(src2, scale=0.3), Indicate(bk, color=WHITE),
                  run_time=c.t(0.08 if not fast else 0.03))
        if not fast:
            c.until(self.at_fracs(c, "book")[-1] - 0.1)
        self.sfx("ding", -12)
        self.play(FadeIn(tg, scale=0.6), Indicate(bk, color=WHITE), run_time=c.left(0.6) if not fast else c.t(0.04))
        self.book_lane = VGroup(lbl, bk, hist, later, tg)

    def beat_novel(self, c, fast=False):
        s, y = M["s"], M["lanes"][3]
        lbl = self.lane_label(3, "D", M["names"][3], C_NOVEL)
        xn = X0 + M["xn"]
        bk = book_icon(C_NOVEL, s * 1.0).move_to([xn, y - 0.05, 0])
        writer = person(C_NOVEL, s * 0.9).next_to(bk, LEFT, buff=0.15)
        cl = cloud_icon("#F9A8D4", s * 0.9).next_to(writer, UR, buff=-0.05)
        link = DashedLine([X0, y, 0], writer.get_left() + LEFT * 0.1, color=DIM, stroke_width=4, dash_length=0.12)
        cut = x_icon(0.2 if PORTRAIT else 0.22).move_to(link.get_center()).set_z_index(6)
        inv = am(M["inv"], M["tagf"] + 2, color=C_NOVEL).next_to(bk, RIGHT, buff=0.3)
        tg = self.lane_tag(3, "FICTION", C_NOVEL)
        self.play(FadeIn(lbl, shift=RIGHT * 0.2), FadeIn(writer, scale=0.6), FadeIn(bk, scale=0.6),
                  run_time=c.t(0.15 if not fast else 0.04))
        self.play(FadeIn(cl, scale=0.4, shift=DOWN * 0.1), FadeIn(inv), run_time=c.t(0.15 if not fast else 0.04))
        if not fast:
            c.until(self.at_fracs(c, "novel")[-1] - 0.1)
        self.play(Create(link), run_time=c.t(0.12 if not fast else 0.04))
        self.sfx("pop", -10)
        self.play(FadeIn(cut, scale=0.4), FadeIn(tg, scale=0.6), run_time=c.left(0.6) if not fast else c.t(0.04))
        self.novel_lane = VGroup(lbl, bk, writer, cl, link, cut, inv, tg)

    def key_body(self):
        f = 36 if not PORTRAIT else 30
        l1 = VGroup(tag("PRIMARY", C_EYE, f - 6),
                    am("በክስተቱ ጊዜ · የመጀመሪያ እጅ", f, color=C_EYE)).arrange(RIGHT if not PORTRAIT else DOWN, buff=0.3)
        e1 = lat("eyewitness accounts, diaries, letters, inscriptions, photos", f - 10, color=DIM)
        l2 = VGroup(tag("SECONDARY", C_BOOK, f - 6),
                    am("ቆይቶ · ከሌሎች ምንጮች", f, color=C_BOOK)).arrange(RIGHT if not PORTRAIT else DOWN, buff=0.3)
        e2 = lat("history books, textbooks, articles", f - 10, color=DIM)
        if PORTRAIT:
            e1 = VGroup(lat("eyewitness accounts, diaries,", f - 8, color=DIM),
                        lat("letters, inscriptions, photos", f - 8, color=DIM)).arrange(DOWN, buff=0.08)
            e2 = lat("history books, textbooks", f - 8, color=DIM)
        return [VGroup(l1, e1).arrange(DOWN, buff=0.15), VGroup(l2, e2).arrange(DOWN, buff=0.15)]


VERDICT = {"A": False, "B": False, "C": True, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("primary source",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(self.at_fracs(c, "q1")[-1] - 0.1)
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("event") as c:
            self.beat_event(c)
        with self.cue("eye") as c:
            self.beat_eye(c)
        with self.cue("oral") as c:
            self.beat_oral(c)
        with self.cue("book") as c:
            self.beat_book(c)
        with self.cue("novel") as c:
            self.beat_novel(c)
        with self.cue("key") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "ቁልፍ ሃሳብ", self.key_body())
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[0][2].set_color(INK)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("whynot") as c:
            marks = self.answer_grp[0]
            st = self.at_fracs(c, "whynot")
            for k, i in enumerate((1, 3)):
                c.until(st[k])
                self.play(Indicate(marks[i], scale_factor=1.4), self.opts[i][2].animate.set_color(C_BAD), run_time=0.45)
            self.wait(max(0, c.left(0.3)))
        with self.cue("honest") as c:
            A = self.opts[0]
            warn = VGroup(tag("!", C_ORAL, 24), lat("useful, but passed down — not first-hand", 22, color=C_ORAL))
            warn.arrange(RIGHT, buff=0.15).move_to(A[0]).align_to(A[0], RIGHT).shift(LEFT * 1.0)
            bg = BackgroundRectangle(warn, color=C_CARD, fill_opacity=1, buff=0.06)
            self.play(A.animate.set_opacity(1), A[0].animate.set_stroke(C_ORAL, width=5), run_time=c.t(0.12))
            self.play(FadeIn(bg), FadeIn(warn, shift=LEFT * 0.2), run_time=c.t(0.15))
            c.until(self.at_fracs(c, "honest")[-1] - 0.1)
            row = self.opts[2]
            self.play(Circumscribe(row[0], color=C_ACC), Indicate(self.answer_grp[1]), run_time=c.left(0.7))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                am("“ጸሐፊው እዚያ ነበር?”  →  primary", 36, color=C_EYE, weight=BOLD),
                am("“ቆይቶ ከሌሎች ምንጮች?”  →  secondary", 36, color=C_BOOK, weight=BOLD)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "የሰው ዘር መገኛ · Genus Homo")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, f=0.5)
        self.build_question(Q, highlight=("primary source",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), Write(self.q_stem), run_time=c.t(0.2))
            tts = SCRIPT["cues"]["tt_q"]["tts"]
            opt_start = c.dur * tts.find("ትውፊት") / len(tts)
            span = c.dur - opt_start
            for i, row in enumerate(self.opts):
                c.until(opt_start + span * i / 4.4)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_eye") as c:
            self.clear(0.3)
            self.build_axis(c, quick=True)
            self.beat_eye(c, f=0.8)
        with self.cue("tt_oral") as c:
            self.beat_oral(c, fast=True)
            self.beat_book(c, fast=True)
            self.beat_novel(c, fast=True)
            self.wait(max(0, c.left(0.3)))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT)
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
