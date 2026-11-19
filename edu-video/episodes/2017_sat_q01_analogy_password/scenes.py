"""2017 E.C. SAT · Question 1 — analogy KEY : LOCK ; ____ : Computer  (answer B, Password).

Method shown: build a bridge sentence from the first pair ("a KEY unlocks a LOCK"), copy the same
arrow pattern onto the second pair ("a ____ unlocks a COMPUTER"), then drop each option into the blank.
Colour code (everywhere): opener (key / the blank) = orange, the thing that gets opened (lock / computer) = blue,
the relation arrow "unlocks" = green, a failed test = red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]
C_OPEN = "#FB923C"      # the opener: key, the blank, password — orange
C_LOCKED = C_VX         # the thing opened: lock, computer — blue
C_REL = C_VEL           # the relation arrow "unlocks" — green
C_STEEL = "#1E3A5F"
WORDS = {"A": "Monitor", "B": "Password", "C": "Server", "D": "Screen"}

if PORTRAIT:
    M = dict(lx=-2.25, rx=1.55, y1=3.05, y2=0.35, s=0.78, lbl=0.95, arr=(-1.35, 0.45), font=24,
             banner=4.85, tray_y=-1.75)
else:
    M = dict(lx=-1.5, rx=3.1, y1=1.75, y2=-0.85, s=1.0, lbl=1.05, arr=(-0.35, 1.55), font=28,
             banner=3.4, tray_x=-5.45)


# ------------------------------------------------------------------ drawings
def key_icon(s=1.0, color=C_OPEN):
    """horizontal key, tip pointing right; .tip = point at the end of the blade."""
    bow = Annulus(inner_radius=0.12, outer_radius=0.3, fill_color=color, fill_opacity=1, stroke_width=0)
    shaft = Rectangle(width=1.0, height=0.13, fill_color=color, fill_opacity=1, stroke_width=0)
    shaft.next_to(bow, RIGHT, buff=-0.04)
    teeth = VGroup(*[Rectangle(width=0.09, height=h, fill_color=color, fill_opacity=1, stroke_width=0)
                     for h in (0.2, 0.14, 0.22)]).arrange(RIGHT, buff=0.07)
    teeth.next_to(shaft, DOWN, buff=-0.02).align_to(shaft, RIGHT).shift(LEFT * 0.05)
    k = VGroup(bow, shaft, teeth).scale(s)
    k.tip_dot = Dot(shaft.get_right(), radius=0.001, fill_opacity=0)
    k.add(k.tip_dot)
    return k


def padlock(s=1.0):
    body = RoundedRectangle(corner_radius=0.14, width=1.15, height=0.92, fill_color=C_STEEL, fill_opacity=1,
                            stroke_color=C_LOCKED, stroke_width=5)
    r = 0.36
    top = body.get_top()
    arc = Arc(radius=r, start_angle=PI, angle=-PI, arc_center=top + UP * 0.25, stroke_color="#CBD5E1", stroke_width=10)
    legs = VGroup(Line(top + LEFT * r + DOWN * 0.05, top + LEFT * r + UP * 0.25),
                  Line(top + RIGHT * r + DOWN * 0.05, top + RIGHT * r + UP * 0.25)).set_stroke("#CBD5E1", 10)
    shackle = VGroup(legs, arc)
    hole = VGroup(Circle(radius=0.09, fill_color=BG, fill_opacity=1, stroke_width=0),
                  Polygon([-0.05, 0, 0], [0.05, 0, 0], [0.0, -0.2, 0], fill_color=BG, fill_opacity=1, stroke_width=0)
                  ).move_to(body.get_center() + DOWN * 0.02)
    g = VGroup(shackle, body, hole).scale(s)
    g.shackle, g.body, g.hole = shackle, body, hole
    return g


def mini_lock(s=1.0, color=INK):
    body = RoundedRectangle(corner_radius=0.04, width=0.3, height=0.24, fill_color=color, fill_opacity=1, stroke_width=0)
    arc = Arc(radius=0.1, start_angle=0, angle=PI, arc_center=body.get_top(), stroke_color=color, stroke_width=4)
    legs = VGroup(Line(body.get_top() + LEFT * 0.1, body.get_top() + LEFT * 0.1 + DOWN * 0.02),
                  Line(body.get_top() + RIGHT * 0.1, body.get_top() + RIGHT * 0.1 + DOWN * 0.02)).set_stroke(color, 4)
    g = VGroup(VGroup(arc, legs), body).scale(s)
    g.shackle = g[0]
    return g


def computer(s=1.0):
    """monitor with a login screen: avatar, an empty field with a cursor, a small closed lock."""
    frame = RoundedRectangle(corner_radius=0.1, width=2.6, height=1.7, fill_color="#0B1220", fill_opacity=1,
                             stroke_color=C_LOCKED, stroke_width=5)
    neck = Rectangle(width=0.3, height=0.26, fill_color="#475569", fill_opacity=1, stroke_width=0).next_to(frame, DOWN, buff=0)
    foot = RoundedRectangle(corner_radius=0.05, width=1.0, height=0.1, fill_color="#475569", fill_opacity=1,
                            stroke_width=0).next_to(neck, DOWN, buff=0)
    screen = RoundedRectangle(corner_radius=0.06, width=2.4, height=1.5, fill_color="#111C33", fill_opacity=1,
                              stroke_width=0).move_to(frame)
    avatar = VGroup(Circle(radius=0.2, fill_color="#334155", fill_opacity=1, stroke_width=0),
                    Circle(radius=0.07, fill_color="#94A3B8", fill_opacity=1, stroke_width=0).shift(UP * 0.04),
                    Arc(radius=0.11, start_angle=PI * 0.15, angle=PI * 0.7, stroke_color="#94A3B8", stroke_width=3)
                    .shift(DOWN * 0.15)).move_to(screen.get_center() + UP * 0.38)
    field = RoundedRectangle(corner_radius=0.06, width=1.55, height=0.3, fill_color="#E2E8F0", fill_opacity=1,
                             stroke_width=0).move_to(screen.get_center() + DOWN * 0.12)
    cursor = Line(UP * 0.1, DOWN * 0.1, stroke_color="#0F172A", stroke_width=3).move_to(field.get_left() + RIGHT * 0.14)
    lock = mini_lock(1.0, color=C_LOCKED).move_to(screen.get_center() + DOWN * 0.52)
    g = VGroup(neck, foot, frame, screen, avatar, field, cursor, lock).scale(s)
    g.frame, g.screen, g.field, g.cursor, g.lock = frame, screen, field, cursor, lock
    return g


def slot(s=1.0):
    box = RoundedRectangle(corner_radius=0.12, width=2.0, height=0.8, stroke_color=C_OPEN, stroke_width=4)
    g = VGroup(DashedVMobject(box, num_dashes=28), lat("?", 44, color=C_OPEN, weight=BOLD)).scale(s)
    g.box = box.scale(s)
    return g


def word_tile(letter, word, s=1.0, w=2.0):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=0.62, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=DIM, stroke_width=2.5)
    t = VGroup(lat(letter, 24, color=C_ACCENT, weight=BOLD), lat(word, 24, weight=BOLD)).arrange(RIGHT, buff=0.18)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    g = VGroup(box, t.move_to(box)).scale(s)
    g.box = box
    return g


def rel_arrow(x0, x1, y, color=C_REL, s=1.0):
    a = Arrow(RIGHT * x0 + UP * y, RIGHT * x1 + UP * y, buff=0, color=color, stroke_width=8, max_tip_length_to_length_ratio=0.22)
    t = lat("unlocks", round(M["font"] * 0.9), color=color, weight=BOLD).next_to(a, UP, buff=0.1)
    return VGroup(a, t)


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        s = 0.8 if PORTRAIT else 1.0
        y1, y2 = (1.9, -0.2) if PORTRAIT else (1.2, -1.0)
        x0, x1 = (-2.1, 1.4) if PORTRAIT else (-2.6, 2.6)
        k = key_icon(s).move_to(RIGHT * x0 + UP * y1)
        lk = padlock(s).move_to(RIGHT * x1 + UP * y1)
        colon1 = lat(":", 70, weight=BOLD).move_to(RIGHT * (x0 + x1) / 2 + UP * y1)
        q = lat("?", 90, color=C_OPEN, weight=BOLD).move_to(RIGHT * x0 + UP * y2)
        pc = computer(s * 0.75).move_to(RIGHT * x1 + UP * y2)
        colon2 = colon1.copy().move_to(RIGHT * (x0 + x1) / 2 + UP * y2)
        title = lat("KEY : LOCK  =  ? : COMPUTER", 40 if PORTRAIT else 52, weight=BOLD)
        fit(title)
        title.move_to(L["cx"] * RIGHT + UP * (4.4 if PORTRAIT else 3.1))
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=c.t(0.12 * f))
        self.play(FadeIn(k, shift=RIGHT * 0.4), FadeIn(colon1), FadeIn(lk, shift=LEFT * 0.4), run_time=c.t(0.18 * f))
        self.play(FadeIn(pc, shift=LEFT * 0.4), FadeIn(colon2), run_time=c.t(0.15 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.4), run_time=c.t(0.1 * f))
        self.play(Wiggle(q), run_time=c.t(0.15 * f))
        self.hook = VGroup(title, k, colon1, lk, q, colon2, pc)
        self.hook_q = q

    def beat_hook_q(self, c, f=1.0):
        chips = VGroup(*[word_tile(L_, w, 0.8 if PORTRAIT else 1.0, 2.0) for L_, w in WORDS.items()])
        if PORTRAIT:
            chips.arrange_in_grid(2, 2, buff=0.2).move_to(L["cx"] * RIGHT + DOWN * 1.65)
        else:
            chips.arrange(RIGHT, buff=0.3).move_to(DOWN * 2.45)
        self.play(LaggedStart(*[FadeIn(ch, shift=UP * 0.25) for ch in chips], lag_ratio=0.25), run_time=c.t(0.35 * f))
        self.play(Wiggle(self.hook_q, scale_value=1.3), run_time=c.left(0.6))
        self.hook.add(chips)

    # ------------------------------------------------------------------ options (one cue, pop at each onset)
    def beat_opts(self, c):
        for i, row in enumerate(self.opts):
            c.until(c.onset(i, 0.05 + 0.23 * i) - 0.05)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A, D = self.opts[0], self.opts[3]
        qs = VGroup()
        for row in (A, D):
            qs.add(lat("?", 34, color=C_ACC, weight=BOLD).move_to(row[0].get_right() + LEFT * 0.45))
        self.play(A[0].animate.set_stroke(C_ACC, width=5), A[2].animate.set_color(C_ACC), run_time=c.t(0.12))
        c.until(c.onset(1, 0.35))
        self.play(FadeIn(qs[0], scale=0.4), Wiggle(A[2]), run_time=c.t(0.15))
        c.until(c.onset(2, 0.55))
        self.play(D[0].animate.set_stroke(C_ACC, width=5), D[2].animate.set_color(C_ACC), FadeIn(qs[1], scale=0.4),
                  Wiggle(D[2]), run_time=c.t(0.15))
        self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.6))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("build a bridge sentence", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the bridge lab
    def build_lab(self):
        s = M["s"]
        self.banner = am("የድልድይ ዓረፍተ ነገር · bridge sentence", 30 if PORTRAIT else 34, color=C_REL, weight=BOLD)
        fit(self.banner)
        self.banner.move_to(L["cx"] * RIGHT + UP * M["banner"])
        # row 1: KEY --unlocks--> LOCK
        self.key = key_icon(s * 1.15).move_to(RIGHT * M["lx"] + UP * M["y1"])
        self.lock = padlock(s * 1.15).move_to(RIGHT * M["rx"] + UP * M["y1"])
        self.lock.shift(UP * (M["y1"] - self.lock.body.get_center()[1]))
        self.arr1 = rel_arrow(*M["arr"], M["y1"])
        f = M["font"]
        self.l1a = VGroup(lat("A", f, color=DIM), lat("KEY", f + 4, color=C_OPEN, weight=BOLD)).arrange(RIGHT, buff=0.12)
        self.l1b = VGroup(lat("a", f, color=DIM), lat("LOCK", f + 4, color=C_LOCKED, weight=BOLD)).arrange(RIGHT, buff=0.12)
        self.l1a.move_to(RIGHT * M["lx"] + UP * (M["y1"] - M["lbl"]))
        self.l1b.move_to(RIGHT * M["rx"] + UP * (M["y1"] - M["lbl"]))
        # row 2: ____ --unlocks--> COMPUTER
        self.slot = slot(s).move_to(RIGHT * M["lx"] + UP * M["y2"])
        self.pc = computer(s * 0.95).move_to(RIGHT * M["rx"] + UP * (M["y2"] + 0.1))
        self.arr2 = rel_arrow(*M["arr"], M["y2"])
        self.blank = lat("____", f + 4, color=C_OPEN, weight=BOLD)
        self.l2a = VGroup(lat("A", f, color=DIM), self.blank).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
        self.l2b = VGroup(lat("a", f, color=DIM), lat("COMPUTER", f + 4, color=C_LOCKED, weight=BOLD)).arrange(RIGHT, buff=0.12)
        self.l2a.move_to(RIGHT * M["lx"] + UP * (M["y2"] - M["lbl"] - 0.15 * s))
        self.l2b.move_to(RIGHT * M["rx"] + UP * (M["y2"] - M["lbl"] - 0.15 * s))
        # option tray
        tw = 1.5 if PORTRAIT else 2.1
        self.tray = VGroup(*[word_tile(L_, w, 1.0, tw) for L_, w in WORDS.items()])
        if PORTRAIT:
            self.tray.arrange(RIGHT, buff=0.1)
            fit(self.tray)
            self.tray.move_to(L["cx"] * RIGHT + UP * M["tray_y"])
        else:
            self.tray.arrange(DOWN, buff=0.22).move_to(RIGHT * M["tray_x"] + UP * 0.45)
        self.tray_home = [t.get_center() for t in self.tray]

    def beat_bridge1(self, c):
        self.build_lab()
        # the key + padlock, big, then the key turns
        big = 1.35
        lock_big = self.lock.copy().scale(big).move_to(L["cx"] * RIGHT + RIGHT * 1.2 + UP * 0.4)
        key_big = self.key.copy().scale(big).move_to(L["cx"] * RIGHT + LEFT * 2.6 + UP * 0.4)
        self.play(FadeIn(lock_big, shift=UP * 0.2), FadeIn(key_big, shift=RIGHT * 0.3), run_time=c.t(0.15))
        hole = lock_big.hole.get_center()
        self.play(key_big.animate.shift(hole - key_big.tip_dot.get_center() + LEFT * 0.05), run_time=c.t(0.18))
        c.until(c.onset(1, 0.55) - 0.1)
        self.sfx("tick", -6)
        # the key turns about its own blade: the bow swings edge-on, as seen from the front
        self.play(Rotate(key_big, PI / 2 * 0.97, about_point=hole, axis=RIGHT), run_time=c.t(0.16))
        self.sfx("ding", -10)
        self.play(lock_big.shackle.animate.shift(UP * 0.35 * big * M["s"]),
                  lock_big.body.animate.set_stroke(C_REL, width=7), run_time=c.t(0.1))
        self.play(Flash(lock_big.body, color=C_REL, line_length=0.3), run_time=c.left(0.6))
        self.key_big, self.lock_big = key_big, lock_big

    def beat_bridge2(self, c):
        self.play(Rotate(self.key_big, -PI / 2 * 0.97, about_point=self.lock_big.hole.get_center(), axis=RIGHT),
                  run_time=c.t(0.08))
        opened = self.lock.copy()
        opened.shackle.shift(UP * 0.35 * M["s"] * 1.15)
        opened.body.set_stroke(C_REL, width=6)
        self.play(FadeIn(self.banner, shift=DOWN * 0.2),
                  Transform(self.key_big, self.key), Transform(self.lock_big, opened), run_time=c.t(0.2))
        self.remove(self.key_big, self.lock_big)
        self.add(self.key, opened)
        self.lock_open = opened
        self.play(FadeIn(self.l1a, shift=UP * 0.2), run_time=c.t(0.1))
        c.until(c.onset(1, 0.5) - 0.1)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(self.arr1[0]), Write(self.arr1[1]), run_time=c.t(0.18))
        self.play(FadeIn(self.l1b, shift=UP * 0.2), run_time=c.t(0.1))
        self.play(Indicate(self.arr1, color=C_REL, scale_factor=1.15), run_time=c.left(0.6))

    def beat_bridge3(self, c):
        self.play(FadeIn(self.pc, shift=UP * 0.2), FadeIn(self.l2b), run_time=c.t(0.15))
        ghost = self.arr1.copy()
        self.play(ghost.animate.move_to(self.arr2), run_time=c.t(0.18))
        self.remove(ghost)
        self.add(self.arr2)
        c.until(c.onset(2, 0.5) - 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(self.slot, scale=0.8), FadeIn(self.l2a), run_time=c.t(0.12))
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in self.tray], lag_ratio=0.2), run_time=c.t(0.18))
        self.play(Indicate(self.slot[1], color=C_OPEN, scale_factor=1.5), run_time=c.left(0.6))

    # ---- testing an option in the blank
    def put_in(self, i, rt):
        tile = self.tray[i]
        word = lat(WORDS["ABCD"[i]].upper(), M["font"] + 4, color=C_OPEN, weight=BOLD).move_to(self.blank, aligned_edge=LEFT)
        word.align_to(self.blank, DOWN)
        self.sfx("whoosh", -14)
        self.play(tile.animate.move_to(self.slot), self.slot[1].animate.set_opacity(0),
                  Transform(self.blank, word), run_time=rt)

    def reject(self, i, note, rt):
        tile = self.tray[i]
        self.sfx("tick", -8)
        n = am(note, round(M["font"] * 0.85), color=C_BAD, weight=BOLD)
        n.next_to(self.slot, UP, buff=0.12)
        self.play(self.arr2.animate.set_color(C_BAD), self.pc.frame.animate.set_stroke(C_BAD),
                  Wiggle(self.pc, scale_value=1.0, rotation_angle=0.03 * TAU, n_wiggles=4),
                  FadeIn(n), run_time=rt * 0.6)
        x = x_mark(r=0.17 if PORTRAIT else 0.2)
        home = self.tray_home[i]
        x.move_to(home + RIGHT * (tile.width / 2 - 0.05) + UP * 0.22)
        self.play(tile.animate.move_to(home).set_opacity(0.5), FadeIn(x, scale=0.5), FadeOut(n),
                  self.arr2.animate.set_color(C_REL), self.pc.frame.animate.set_stroke(C_LOCKED), run_time=rt * 0.4)
        self.add(x)
        return x

    def beat_test1(self, c):
        self.put_in(0, c.t(0.12))
        c.until(c.onset(1, 0.3) - 0.05)
        self.reject(0, "ምስል ያሳያል", c.t(0.25))
        c.until(c.onset(3, 0.7) - 0.15)
        self.put_in(3, c.t(0.1))
        self.reject(3, "ምስል ያሳያል", c.left(0.85))

    def beat_test2(self, c):
        self.put_in(2, c.t(0.14))
        srv = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.55, height=0.16, fill_color="#334155", fill_opacity=1,
                                        stroke_color=C_LOCKED, stroke_width=2) for _ in range(3)]).arrange(DOWN, buff=0.04)
        for r in srv:
            r.add(Dot(r.get_right() + LEFT * 0.08, radius=0.025, color=C_REL))
        srv.scale(M["s"]).next_to(self.slot, UP, buff=0.12)
        c.until(c.onset(1, 0.3) - 0.05)
        self.play(FadeIn(srv, shift=UP * 0.2), run_time=c.t(0.12))
        c.until(c.onset(2, 0.55) - 0.1)
        self.play(FadeOut(srv), run_time=0.2)
        self.reject(2, "ሌላ computer", c.left(0.8))

    def beat_testB(self, c, quick=False):
        self.put_in(1, c.t(0.12) if not quick else 0.25)
        dots = VGroup(*[Dot(radius=0.045 * M["s"], color="#0F172A") for _ in range(6)]).arrange(RIGHT, buff=0.06 * M["s"])
        dots.move_to(self.pc.field).align_to(self.pc.field, LEFT).shift(RIGHT * 0.15 * M["s"])
        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.5),
                  self.pc.cursor.animate.shift(RIGHT * (dots.width + 0.06)), run_time=c.t(0.18) if not quick else 0.4)
        self.sfx("ding", -8)
        desk = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.32, height=0.26, fill_color=col, fill_opacity=1,
                                         stroke_width=0) for col in ("#F472B6", C_ACC, C_REL, C_VX)]).arrange(RIGHT, buff=0.14)
        desk.scale(M["s"]).move_to(self.pc.screen.get_center() + DOWN * 0.42 * M["s"])
        ok = lat("unlocked", round(M["font"] * 0.8), color=C_REL, weight=BOLD).move_to(self.pc.screen.get_center() + UP * 0.12 * M["s"])
        self.play(self.pc.lock.shackle.animate.shift(UP * 0.08), self.pc.lock.animate.set_color(C_REL),
                  self.pc.frame.animate.set_stroke(C_REL, width=7), self.arr2.animate.set_color(C_REL),
                  self.tray[1].box.animate.set_stroke(C_REL, width=5), run_time=c.t(0.1) if not quick else 0.25)
        self.play(FadeOut(VGroup(self.pc[4], self.pc.field, self.pc.cursor, dots, self.pc.lock)),
                  self.pc.screen.animate.set_fill("#14532D"), FadeIn(ok), FadeIn(desk, shift=UP * 0.1),
                  run_time=c.t(0.12) if not quick else 0.3)
        chk = check_mark(r=0.2 if PORTRAIT else 0.24).move_to(self.slot.get_corner(UR)).set_z_index(10)
        self.sfx("sparkle", -10)
        self.play(FadeIn(chk, scale=0.5), Indicate(self.arr1[0], color=WHITE), Indicate(self.arr2[0], color=WHITE),
                  Flash(self.pc.frame, color=C_REL, line_length=0.3), run_time=c.left(0.7))

    def tip_body(self):
        f = 32 if PORTRAIT else 38
        return [am("① ጥንዱን በአንድ ዓረፍተ ነገር አገናኙ", f, weight=BOLD),
                lat("“A KEY unlocks a LOCK”", f, color=C_REL, weight=BOLD),
                am("② ያንኑ ዓረፍተ ነገር በየምርጫው ሞክሩ", f, weight=BOLD)]

    def beat_whynot(self, c):
        marks = self.answer_grp[0]
        notes = {0: "part of the computer", 3: "part of the computer", 2: "another computer"}
        fs = 18 if PORTRAIT else 22
        labels = {}
        for i, t in notes.items():
            lbl = lat(t, fs, color=C_BAD).next_to(self.opts[i][2], RIGHT, buff=0.6)
            labels[i] = lbl
        c.until(c.onset(0, 0.05))
        self.play(*[Indicate(marks[i], scale_factor=1.4) for i in (0, 3)], FadeIn(labels[0]), FadeIn(labels[3]),
                  self.opts[0][2].animate.set_color(C_BAD), self.opts[3][2].animate.set_color(C_BAD), run_time=0.5)
        c.until(c.onset(2, 0.45))
        self.play(Indicate(marks[2], scale_factor=1.4), FadeIn(labels[2]), self.opts[2][2].animate.set_color(C_BAD),
                  run_time=0.5)
        self.wait(max(0, c.left(0.3)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook_q(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("________",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(c.onset(1, 0.25))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.6))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("bridge1") as c:
            self.beat_bridge1(c)
        with self.cue("bridge2") as c:
            self.beat_bridge2(c)
        with self.cue("bridge3") as c:
            self.beat_bridge3(c)
        with self.cue("test1") as c:
            self.beat_test1(c)
        with self.cue("test2") as c:
            self.beat_test2(c)
        with self.cue("testB") as c:
            self.beat_testB(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር · analogy", self.tip_body())
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ሌላ analogy ጥያቄ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.55)
            self.beat_hook_q(c, f=0.4)
        self.build_question(Q, highlight=("________",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=c.left(0.7))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bridge") as c:
            self.clear(0.3)
            self.build_lab()
            self.play(FadeIn(self.banner), FadeIn(self.key), FadeIn(self.lock), FadeIn(self.l1a), run_time=c.t(0.12))
            k0 = self.key.copy()
            hole = self.lock.hole.get_center()
            self.play(self.key.animate.shift(hole - self.key.tip_dot.get_center() + LEFT * 0.04), run_time=c.t(0.1))
            self.sfx("tick", -6)
            self.play(Rotate(self.key, PI / 2 * 0.97, about_point=hole, axis=RIGHT), run_time=c.t(0.08))
            self.sfx("ding", -10)
            self.play(self.lock.shackle.animate.shift(UP * 0.3 * M["s"]), self.lock.body.animate.set_stroke(C_REL, width=6),
                      run_time=c.t(0.06))
            self.play(Transform(self.key, k0), GrowArrow(self.arr1[0]), Write(self.arr1[1]), FadeIn(self.l1b),
                      run_time=c.t(0.14))
            c.until(c.onset(2, 0.55) - 0.1)
            ghost = self.arr1.copy()
            self.play(FadeIn(self.pc), FadeIn(self.l2b), FadeIn(self.slot), FadeIn(self.l2a),
                      ghost.animate.move_to(self.arr2), run_time=c.t(0.15))
            self.remove(ghost)
            self.add(self.arr2)
            self.play(FadeIn(self.tray), Indicate(self.slot[1], color=C_OPEN, scale_factor=1.5), run_time=c.left(0.7))
        with self.cue("tt_test") as c:
            for i, k in ((0, 0), (2, 1), (3, 2)):
                c.until(c.onset(k, 0.08 + 0.2 * k) - 0.05)
                self.put_in(i, 0.25)
                self.reject(i, "አይከፍትም", 0.45)
            c.until(c.onset(3, 0.72) - 0.1)
            self.beat_testB(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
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
