"""2017 E.C. English · Question 2 — the writer's tone in the homelessness passage: Criticism (answer D).

What the animation shows:
    * a TONE METER: a half dial from − (Criticism, red) through neutral (grey) to + (Appreciation, light green;
      Praise, green). Every loaded word/phrase of the passage is highlighted in a verbatim excerpt, flies onto the
      dial as a pin at its own score, a thin "ghost" needle shows that ONE phrase's tone, and the thick main needle
      shows the running (weighted) average = the tone of the passage so far. Live readouts: the zone name under the
      hub, and − / + counters.
    * scores (chosen for the picture, ordinal only): haggard character −0.6, a danger to public safety −0.9,
      the homeless themselves −0.8, chosen the life styles −0.6, deserve every effort +0.8, responsible citizens
      +0.7, simply laziness −0.9, use the system −0.8, no responsibility at all −1.0.
      Average: −0.75 → −0.73 → (¶4–5) −0.23 neutral! → concession ("Let me qualify…", "But they are not the real
      problem"): the two + pins are set aside by the writer himself, weight 0.3 → −0.53 → (¶6) −0.68 Criticism.
    * the four words as cards with icons (heart = appreciation, star = praise, white flag = appeasement,
      magnifier with ✗ = criticism); the dial's zone labels are transformed from those cards.
    * why not A/B (positive, only for the few temporary homeless) and C (giving in to calm someone; the writer
      blames directly). Exam rule: tone = the whole passage, go where most of the words point.
On-screen passage text = short verbatim excerpts (full passage: passage.txt).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea, everywhere (dial, cards, highlights, subtitles)
C_NEG = "#F43F5E"     # criticism / negative words      -> rose red
C_NEU = "#64748B"     # neutral                         -> slate
C_APP = "#A7F3D0"     # appreciation (mild +)           -> mint
C_PRA = "#4ADE80"     # praise (strong +)               -> green
C_APS = "#E2E8F0"     # appeasement (white flag)        -> white
C_CON = C_ACC         # concession markers              -> yellow
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"Criticism|ይተቻል|ቀይ ዞን", C_NEG), (r"Praise", C_PRA), (r"Appreciation", C_APP),
                    (r"Appeasement", C_APS), (r"tone meter|tone", C_ACC)]

ZONES = [(-1.0, -0.3, C_NEG, "Criticism"), (-0.3, 0.25, C_NEU, "neutral"),
         (0.25, 0.65, C_APP, "Appreciation"), (0.65, 1.0, C_PRA, "Praise")]

KEEP = ("haggard character", "a danger to public safety", "That group is the homeless themselves.",
        "the homeless themselves", "chosen the life styles they lead", "Let me qualify what I just said.",
        "deserve every effort", "But they are not the real problem.", "responsible citizens", "simply laziness",
        "use the system", "no responsibility at all")

EX = {   # verbatim excerpts ("…" = cut)
    1: [("¶1", "You can hardly step out of your house these days without meeting some haggard character who asks "
                "you for a cigarette … they have become a danger to public safety.")],
    2: [("¶2", "… the group most responsible for the homeless being the way they are received the least blame. "
                "That group is the homeless themselves."),
        ("¶3", "… many of them seem to have chosen the life styles they lead.")],
    3: [("¶4", "Let me qualify what I just said. … These people deserve every effort to help them back on their feet."),
        ("¶5", "But they are not the real problem. … Even while \"down on their luck\", they are responsible citizens …")],
    6: [("¶6", "Whether because of mental illness, alcoholism, poor education, drug addiction, or simply laziness, "
                "these homeless are content to remain as they are. … The sophisticated among them have learned to "
                "use the system … these homeless prefer a life of no responsibility at all.")],
}

if PORTRAIT:
    G = dict(hook_c=(-0.3, -0.9), hook_R=2.0, tt_c=(-0.3, -0.75), tt_R=2.05, lab=21)
else:
    G = dict(hook_c=(0.0, -1.05), hook_R=2.0, lab_c=(3.45, -0.6), lab_R=2.15, lab=22,
             panel_x=-3.45, panel_w=6.6, panel_top=2.75, p_size=23)


def ang(s):
    return PI / 2 - s * PI / 2


def unit(a):
    return np.array([np.cos(a), np.sin(a), 0.0])


def zone_of(s):
    for a, b, col, name in ZONES:
        if s <= b + 1e-9:
            return name, col
    return ZONES[-1][3], ZONES[-1][2]


def pwrap(text, width, size, keep=KEEP, color=INK, line_buff=0.14, weight=NORMAL):
    """word wrap that never breaks inside the phrases in `keep` (so each can be highlighted as one piece)."""
    s = text
    for i, p in enumerate(keep):
        s = s.replace(p, f"\x01{i}\x02")

    def restore(t):
        for i, p in enumerate(keep):
            t = t.replace(f"\x01{i}\x02", p)
        return t

    toks = [restore(t) for t in s.split()]
    lines, cur = [], ""
    for t in toks:
        trial = (cur + " " + t).strip()
        if cur and lat(trial, size, weight=weight).width > width:
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    out = VGroup()
    for ln in lines:
        m = lat(ln, size, color=color, weight=weight)
        m.src = ln
        out.add(m)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)


def seek(lines, phrase):
    for ln in lines:
        g = find_word(ln, phrase)
        if g is not None:
            return g
    return None


def marker(glyphs, color, opacity=0.36):
    r = Rectangle(width=glyphs.width + 0.12, height=max(glyphs.height, 0.2) + 0.12, stroke_width=0,
                  fill_color=color, fill_opacity=opacity).move_to(glyphs)
    return r.set_z_index(-1)


def pill(text, color, size=22, maker=lat, fill=BG):
    t = maker(text, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.34, height=t.height + 0.24, stroke_color=color,
                           stroke_width=2.5, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def quote_chip(tag, text, color, width, size):
    """a verbatim quote on a paper card with its paragraph tag."""
    tg = pill(tag, C_VX, size - 4)
    body = pwrap(text, width - tg.width - 0.7, size, keep=(), weight=BOLD)
    row = VGroup(tg, body).arrange(RIGHT, buff=0.25, aligned_edge=UP)
    box = RoundedRectangle(corner_radius=0.16, width=row.width + 0.45, height=row.height + 0.38, stroke_color=color,
                           stroke_width=3.5, fill_color=C_PAPER, fill_opacity=1)
    return VGroup(box, row.move_to(box))


# ------------------------------------------------------------------ icons (one per word)
def heart(color=C_APP, s=1.0):
    t = np.linspace(0, TAU, 80)
    pts = [np.array([16 * np.sin(u) ** 3, 13 * np.cos(u) - 5 * np.cos(2 * u) - 2 * np.cos(3 * u) - np.cos(4 * u), 0]) / 34
           for u in t]
    return VMobject(fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2).set_points_smoothly(pts).scale(s)


def star(color=C_PRA, s=1.0):
    st = Star(5, outer_radius=0.5, inner_radius=0.22, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
    rays = VGroup(*[Line(unit(a) * 0.62, unit(a) * 0.8, color=color, stroke_width=4)
                    for a in np.linspace(PI / 2 + PI / 5, PI / 2 + PI / 5 + TAU, 5, endpoint=False)])
    return VGroup(st, rays).scale(s)


def white_flag(color=C_APS, s=1.0):
    pole = Line(DOWN * 0.55, UP * 0.55, color="#94A3B8", stroke_width=6).shift(LEFT * 0.35)
    xs = np.linspace(0, 0.75, 12)
    top = [np.array([-0.35 + x, 0.5 + 0.06 * np.sin(6 * x), 0]) for x in xs]
    bot = [np.array([-0.35 + x, 0.05 + 0.06 * np.sin(6 * x), 0]) for x in xs[::-1]]
    flag = VMobject(fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2).set_points_as_corners(top + bot + [top[0]])
    return VGroup(pole, flag).scale(s)


def crit_icon(color=C_NEG, s=1.0):
    ring = Circle(radius=0.36, color=color, stroke_width=7).shift(UL * 0.08)
    handle = Line(ring.point_at_angle(-PI / 4), ring.point_at_angle(-PI / 4) + 0.33 * (RIGHT + DOWN), color=color,
                  stroke_width=10)
    d = 0.14
    x = VGroup(Line(UL * d, DR * d, color=color, stroke_width=6), Line(UR * d, DL * d, color=color, stroke_width=6)).move_to(ring)
    return VGroup(ring, handle, x).scale(s)


WORDS = [("A", "Appreciation", "ማድነቅ · ዋጋ መስጠት", "+", C_APP, heart),
         ("B", "Praise", "በግልጽ ማሞገስ", "+ +", C_PRA, star),
         ("C", "Appeasement", "ለማረጋጋት እሺ ማለት", "giving in", C_APS, white_flag),
         ("D", "Criticism", "ስህተትን መተቸት", "−", C_NEG, crit_icon)]


def word_card(letter, word, gloss, sign, color, icon, w, h):
    box = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=color, stroke_width=3,
                           fill_color=C_CARD, fill_opacity=1)
    ic = icon(color, 0.95)
    wd = lat(word, 30 if PORTRAIT else 32, color=color, weight=BOLD)
    gl = am(gloss, 22 if PORTRAIT else 24)
    sg = lat(sign, 26, color=color, weight=BOLD)
    col = VGroup(ic, wd, gl, sg).arrange(DOWN, buff=0.2)
    fit(col, w - 0.3)
    col.move_to(box)
    lt = lat(letter, 24, color=C_ACCENT, weight=BOLD).move_to(box.get_corner(UL) + DR * 0.3)
    g = VGroup(box, lt, ic, wd, gl, sg)
    g.word = wd
    return g


def mini_page(n, hot, color, w=2.4):
    """a little page of n text bars; bars in `hot` are highlighted in `color`."""
    bars = VGroup()
    for i in range(n):
        ln = RoundedRectangle(corner_radius=0.04, width=w * (0.86 if i % 3 else 0.7), height=0.11, stroke_width=0,
                              fill_color="#475569", fill_opacity=1)
        bars.add(ln)
    bars.arrange(DOWN, aligned_edge=LEFT, buff=0.13)
    for i in hot:
        bars[i].set_fill(color, 1)
    page = RoundedRectangle(corner_radius=0.12, width=w + 0.4, height=bars.height + 0.45, stroke_color=DIM,
                            stroke_width=2, fill_color=C_PAPER, fill_opacity=1)
    return VGroup(page, bars.move_to(page))


def mini_dial(s, r=0.55):
    arcs = VGroup(*[AnnularSector(inner_radius=r * 0.72, outer_radius=r, angle=(b - a) * PI / 2, start_angle=ang(b),
                                  fill_color=col, fill_opacity=0.9, stroke_width=0) for a, b, col, _ in ZONES])
    nd = Line(ORIGIN, unit(ang(s)) * r * 0.85, color=INK, stroke_width=5)
    return VGroup(arcs, nd, Dot(radius=0.05, color=INK))


# ------------------------------------------------------------------ the tone meter
class Meter:
    """Half dial. s = running weighted average of the evidence (main needle), g = the newest phrase (ghost needle)."""

    def __init__(self, center, R, lab=22):
        self.c = np.array([center[0], center[1], 0.0])
        self.R, self.k = R, R / 2.3
        self.s, self.g, self.gop = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        self.ev, self.stack = [], {}
        k = self.k
        self.arcs = VGroup()
        self.labels = VGroup()
        for a, b, col, name in ZONES:
            sec = AnnularSector(inner_radius=R * 0.74, outer_radius=R, angle=(b - a) * PI / 2, start_angle=ang(b),
                                fill_color=col, fill_opacity=0.9, stroke_color=BG, stroke_width=3).shift(self.c)
            self.arcs.add(sec)
            u = unit(ang((a + b) / 2))
            t = lat(name, lab, color=col if name != "neutral" else "#94A3B8", weight=BOLD)
            t.next_to(self.c + u * (R + 0.08), u, buff=0.06)
            self.labels.add(t)
        self.ends = VGroup(lat("−", 34, color=C_NEG, weight=BOLD).next_to(self.c + LEFT * R, DOWN, buff=0.1),
                           lat("+", 34, color=C_PRA, weight=BOLD).next_to(self.c + RIGHT * R, DOWN, buff=0.1))
        self.base = Line(self.c + LEFT * (R + 0.1), self.c + RIGHT * (R + 0.1), color="#334155", stroke_width=3)
        self.needle = always_redraw(self._needle)
        self.ghost = always_redraw(self._ghost)
        self.hub = Dot(self.c, radius=0.13 * k, color=C_ACCENT).set_z_index(9)
        self._rc = {name: lat(name, round(30 * max(k, 0.85)), color=col if name != "neutral" else "#CBD5E1", weight=BOLD)
                    for _, _, col, name in ZONES}
        self.read_pos = self.c + DOWN * 0.48 * max(k, 0.85)
        self.readout = always_redraw(lambda: self._rc[zone_of(self.s.get_value())[0]].copy().move_to(self.read_pos))
        cy = self.read_pos + DOWN * 0.55 * max(k, 0.85)
        self.negI = Integer(0, font_size=34, color=C_NEG)
        self.posI = Integer(0, font_size=34, color=C_PRA)
        self.negC = VGroup(lat("−", 30, color=C_NEG, weight=BOLD), self.negI).arrange(RIGHT, buff=0.12).move_to(cy + LEFT * R * 0.55)
        self.posC = VGroup(lat("+", 30, color=C_PRA, weight=BOLD), self.posI).arrange(RIGHT, buff=0.12).move_to(cy + RIGHT * R * 0.55)
        self.counters = VGroup(self.negC, self.posC)
        self.pins = VGroup()

    def _needle(self):
        a = ang(self.s.get_value())
        u, k = unit(a), self.k
        p = np.array([-u[1], u[0], 0])
        return Polygon(self.c + p * 0.1 * k, self.c + u * self.R * 0.86, self.c - p * 0.1 * k, self.c - u * 0.22 * k,
                       fill_color=INK, fill_opacity=1, stroke_color=BG, stroke_width=1.5).set_z_index(8)

    def _ghost(self):
        g = self.g.get_value()
        col = C_NEG if g < 0 else C_PRA
        return Line(self.c, self.c + unit(ang(g)) * self.R * 0.97, color=col, stroke_width=5,
                    stroke_opacity=self.gop.get_value()).set_z_index(7)

    def dial(self):
        return VGroup(self.base, self.arcs, self.labels, self.ends)

    def all(self):
        return VGroup(self.base, self.arcs, self.labels, self.ends, self.pins, self.ghost, self.needle, self.hub,
                      self.readout, self.counters)

    def avg(self):
        w = sum(e["w"] for e in self.ev)
        return sum(e["s"] * e["w"] for e in self.ev) / w if w else 0.0

    def pin_pos(self, s):
        key = round(s * 10)
        n = self.stack.get(key, 0)
        self.stack[key] = n + 1
        return self.c + unit(ang(s)) * (self.R * 0.87 - n * 0.24 * self.k)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ meter animations
    def build_meter(self, m, rt, labels_from=None):
        self.m = m
        self.play(Create(m.base), LaggedStart(*[FadeIn(a, scale=0.9) for a in m.arcs], lag_ratio=0.25),
                  run_time=rt * 0.45)
        if labels_from:
            self.play(*[ReplacementTransform(labels_from[i], m.labels[i]) for i in labels_from],
                      *[FadeIn(m.labels[i]) for i in range(4) if i not in labels_from], FadeIn(m.ends),
                      run_time=rt * 0.3)
        else:
            self.play(FadeIn(m.labels), FadeIn(m.ends), run_time=rt * 0.3)
        self.add(m.ghost)
        self.play(FadeIn(m.needle), FadeIn(m.hub, scale=0.5), FadeIn(m.readout), run_time=rt * 0.25)

    def drop(self, glyphs, text, score, rt=1.8, src=None, extra=None):
        """highlight a phrase, fly it onto the dial as a pin, swing the needles, count it."""
        m = self.m
        col = C_NEG if score < 0 else C_PRA
        anims = []
        if glyphs is not None:
            hl = marker(glyphs, col)
            if extra is not None:
                extra.add(hl)
            anims.append(GrowFromEdge(hl, LEFT))
        chip = pill(text, col, 22 if not PORTRAIT else 21)
        chip.move_to(src if src is not None else glyphs).set_z_index(12)
        self.sfx("pop", -14)
        self.play(*anims, FadeIn(chip, scale=1.15), run_time=rt * 0.2)
        pos = m.pin_pos(score)
        self.sfx("whoosh", -16)
        m.g.set_value(score)
        self.play(chip.animate(path_arc=-0.9 if pos[0] > chip.get_x() else 0.9).scale(0.22).move_to(pos),
                  m.gop.animate.set_value(0.9), run_time=rt * 0.32)
        pin = Dot(pos, radius=0.1 * m.k, fill_color=WHITE, fill_opacity=1, stroke_color=col, stroke_width=4).set_z_index(6)
        m.pins.add(pin)
        m.ev.append(dict(s=score, w=1.0, pin=pin))
        n_neg = sum(1 for e in m.ev if e["s"] < 0)
        n_pos = len(m.ev) - n_neg
        self.sfx("tick", -10)
        self.play(FadeOut(chip, scale=0.5), FadeIn(pin, scale=2.2),
                  ChangeDecimalToValue(m.negI, n_neg) if score < 0 else ChangeDecimalToValue(m.posI, n_pos),
                  run_time=rt * 0.16)
        self.play(m.s.animate.set_value(m.avg()), rate_func=rate_functions.ease_out_back, run_time=rt * 0.32)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        m = Meter(G["hook_c"], G["hook_R"], G["lab"])
        title = am("ያደንቃል ወይስ ይተቻል?", L["title"] - (10 if PORTRAIT else 6), weight=BOLD)
        fit(title)
        if PORTRAIT:
            title.move_to([L["cx"], 4.7, 0])
            qg = quote_chip("¶4", "These people deserve every effort to help them …", C_PRA, 6.3, 22).move_to([L["cx"], 3.45, 0])
            qr = quote_chip("¶1", "… they have become a danger to public safety.", C_NEG, 6.3, 22).move_to([L["cx"], 2.15, 0])
        else:
            title.move_to([0, 3.3, 0])
            qr = quote_chip("¶1", "… they have become a danger to public safety.", C_NEG, 5.6, 22).move_to([-3.9, 2.05, 0])
            qg = quote_chip("¶4", "These people deserve every effort to help them …", C_PRA, 5.6, 22).move_to([3.9, 2.05, 0])
        self.m = m
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), Create(m.base), FadeIn(m.arcs), FadeIn(m.labels), FadeIn(m.ends),
                  FadeIn(m.needle), FadeIn(m.hub), run_time=min(0.5, c.t(0.06)))
        self.add(m.ghost)
        c.until(self.at(c, "ያደንቃል"))
        self.sfx("pop", -10)
        self.play(FadeIn(qg, shift=DOWN * 0.2), m.s.animate.set_value(0.85), run_time=0.6,
                  rate_func=rate_functions.ease_out_back)
        c.until(self.at(c, "ወይስ"))
        self.sfx("pop", -10)
        self.play(FadeIn(qr, shift=DOWN * 0.2), m.s.animate.set_value(-0.85), run_time=0.7,
                  rate_func=rate_functions.ease_out_back)
        c.until(self.at(c, "አንድ ዓረፍተ"))
        q = lat("?", 80, color=C_ACC, weight=BOLD).next_to(m.hub, UP, buff=0.35 * m.k)
        ring = SurroundingRectangle(qg, color=C_ACC, buff=0.06, corner_radius=0.16, stroke_width=5)
        self.sfx("boing", -10)
        self.play(m.s.animate.set_value(0.0), FadeIn(q, scale=0.4), Create(ring), run_time=0.6)
        self.play(m.s.animate.set_value(0.25), rate_func=there_and_back, run_time=max(1 / 30, min(0.6, c.left(0.5))))
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, qg, qr, q, ring, m.base, m.arcs, m.labels, m.ends, m.needle, m.ghost, m.hub)

    def end_hook(self, rt):
        for mob in self.hook:
            mob.suspend_updating()
        self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=rt)
        self.remove(*self.hook)

    # ------------------------------------------------------------------ question
    def color_stem(self):
        for g in self.q_hl:
            g.set_color(C_ACC)

    def beat_opts(self, c):
        cols = (C_APP, C_PRA, C_APS, C_NEG)
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(cols[i], width=4),
                      row[2].animate.set_color(cols[i]), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.play(*[r[0].animate.set_stroke(DIM, width=2.5) for r in self.opts],
                  *[r[2].animate.set_color(INK) for r in self.opts], run_time=max(1 / 30, c.left(0.6)))

    def beat_trap(self, c):
        self.qcard.save_state()
        A, B = self.opts[0], self.opts[1]
        self.play(self.qcard.animate.scale(0.55).move_to([-3.5, 0.1, 0]), run_time=0.5)
        self.play(A[0].animate.set_stroke(C_PRA, width=5), B[0].animate.set_stroke(C_PRA, width=5),
                  self.opts[2].animate.set_opacity(0.35), self.opts[3].animate.set_opacity(0.35), run_time=0.4)
        c.until(self.at(c, "ጸሐፊው"))
        qg = quote_chip("¶4", "These people deserve every effort to help them back on their feet.", C_PRA, 6.0, 22)
        qg.move_to([3.55, 1.9, 0])
        arr = CurvedArrow(qg.get_left() + DOWN * 0.1, VGroup(A, B).get_right() + RIGHT * 0.1, angle=0.5, color=C_PRA,
                          stroke_width=4, tip_length=0.18)
        self.sfx("pop", -10)
        self.play(FadeIn(qg, shift=LEFT * 0.3), run_time=0.45)
        self.play(Create(arr), run_time=0.45)
        c.until(self.at(c, "ግን"))
        pages = VGroup()
        for i in range(6):
            p = RoundedRectangle(corner_radius=0.08, width=0.75, height=0.95, stroke_color=DIM, stroke_width=2,
                                 fill_color=C_PAPER, fill_opacity=1)
            t = lat(f"¶{i + 1}", 20, color=DIM, weight=BOLD).move_to(p)
            pages.add(VGroup(p, t))
        pages.arrange(RIGHT, buff=0.15).move_to([3.55, -0.45, 0])
        pages[3][0].set_stroke(C_PRA, width=4)
        pages[3][1].set_color(C_PRA)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pages], lag_ratio=0.1), run_time=0.6)
        qs = VGroup(*[lat("?", 30, color=C_ACC, weight=BOLD).next_to(pages[i], DOWN, buff=0.12) for i in (0, 1, 2, 4, 5)])
        cap = am("1 አንቀጽ = ሙሉ ምንባቡ?", 30, weight=BOLD, color=C_ACC).next_to(pages, DOWN, buff=0.65)
        self.sfx("boing", -10)
        self.play(FadeIn(qs, scale=0.5), FadeIn(cap, shift=UP * 0.2), run_time=0.45)
        self.play(Wiggle(cap), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ the four words
    def build_words(self):
        if PORTRAIT:
            w, h = 3.05, 2.9
        else:
            w, h = 3.0, 3.4
        cards = VGroup(*[word_card(*row, w, h) for row in WORDS])
        if PORTRAIT:
            cards.arrange_in_grid(2, 2, buff=0.2).move_to([L["cx"], 1.4, 0])
        else:
            cards.arrange(RIGHT, buff=0.28).move_to([0, 0.55, 0])
        self.cards = cards
        return cards

    def show_card(self, card, rt):
        self.sfx("pop", -12)
        self.play(FadeIn(card[0], scale=0.9), FadeIn(card[1]), run_time=rt * 0.3)
        self.play(GrowFromCenter(card[2]), Write(card[3]), run_time=rt * 0.4)
        self.play(FadeIn(card[4], shift=UP * 0.15), FadeIn(card[5], scale=0.6), run_time=rt * 0.3)

    def beat_words1(self, c):
        self.build_words()
        title = am("አራቱ ቃላት", 40, weight=BOLD, color=C_ACCENT).move_to([L["cx"], 3.3 if not PORTRAIT else 4.6, 0])
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.35)
        self.words_title = title
        self.show_card(self.cards[0], 1.2)
        self.play(Flash(self.cards[0][2], color=C_APP, line_length=0.2, num_lines=10), run_time=0.4)
        c.until(self.at(c, "ፕሬይዝ"))
        self.show_card(self.cards[1], 1.2)
        self.play(Flash(self.cards[1][2], color=C_PRA, line_length=0.25, num_lines=12), run_time=0.4)
        c.until(self.at(c, "ሁለቱም"))
        br = Brace(VGroup(self.cards[0], self.cards[1]), DOWN, color=C_PRA, buff=0.12)
        bl = lat("positive", 28, color=C_PRA, weight=BOLD).next_to(br, DOWN, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(bl), run_time=0.5)
        self.pos_brace = VGroup(br, bl)
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_words2(self, c):
        self.show_card(self.cards[2], 1.2)
        fl = self.cards[2][2]
        self.play(fl.animate.shift(DOWN * 0.18), rate_func=there_and_back, run_time=0.5)   # bowing flag: giving in
        c.until(self.at(c, "ክሪቲሲዝም"))
        self.show_card(self.cards[3], 1.2)
        self.play(self.cards[3][2].animate.shift(RIGHT * 0.25), rate_func=wiggle, run_time=0.6)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the method: tone meter
    def beat_meter(self, c):
        m = Meter(G["lab_c"], G["lab_R"], G["lab"])
        words = {0: self.cards[0].word, 1: self.cards[1].word, 3: self.cards[3].word}
        labels_from = {}
        others = [self.words_title, self.pos_brace]
        for card in self.cards:
            others += [card[0], card[1], card[2], card[4], card[5]]
        others.append(self.cards[2][3])
        # the three words on the + / − line fly to their zones (index into ZONES)
        for zi, ci in ((0, 3), (2, 0), (3, 1)):
            labels_from[zi] = words[ci]
        head = lat("TONE METER", 30, color=C_ACC, weight=BOLD).move_to([G["lab_c"][0], 3.3, 0])
        self.play(*[FadeOut(o) for o in others], run_time=0.45)
        self.sfx("whoosh", -12)
        self.build_meter(m, min(2.4, c.t(0.3)), labels_from=labels_from)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(m.counters), run_time=0.4)
        self.meter_head = head
        c.until(self.at(c, "እያንዳንዱ"))
        hint = pill("word → pin → needle", C_ACC, 24).move_to([G["panel_x"], 0.3, 0])
        self.play(FadeIn(hint, shift=RIGHT * 0.2), run_time=0.4)
        self.play(m.s.animate.set_value(-0.25), run_time=0.45)
        self.play(m.s.animate.set_value(0.25), run_time=0.6)
        self.play(m.s.animate.set_value(0.0), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.5)))
        self.play(FadeOut(hint), run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ evidence panels (YouTube)
    def build_panel(self, blocks):
        W = G["panel_w"]
        parts, lines = VGroup(), []
        for tag, text in blocks:
            tg = self.badge(tag, color=C_VX, size=18)
            ls = pwrap(text, W - 0.6, G["p_size"], line_buff=0.15)
            lines += list(ls)
            parts.add(VGroup(tg, ls).arrange(DOWN, aligned_edge=LEFT, buff=0.14))
        parts.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        box = RoundedRectangle(corner_radius=0.18, width=W, height=parts.height + 0.5, stroke_color=C_VX,
                               stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
        parts.move_to(box)
        panel = VGroup(box, parts).move_to([G["panel_x"], 0, 0]).align_to(UP * G["panel_top"], UP)
        panel.lines = lines
        panel.hls = VGroup()
        return panel

    def show_panel(self, blocks, rt=0.6):
        new = self.build_panel(blocks)
        old = getattr(self, "panel", None)
        if old is not None:
            self.play(FadeOut(old), FadeOut(old.hls), run_time=rt * 0.4)
            self.play(FadeIn(new, shift=UP * 0.2), run_time=rt * 0.6)
        else:
            self.play(FadeIn(new, shift=RIGHT * 0.2), run_time=rt)
        self.add(new.hls)
        self.panel = new
        return new

    def ev(self, phrase, short, score, rt=1.8):
        g = seek(self.panel.lines, phrase)
        self.drop(g, short, score, rt=rt, extra=self.panel.hls)

    def beat_ev1(self, c):
        self.show_panel(EX[1])
        c.until(self.at(c, "ሃገርድ"))
        self.ev("haggard character", "haggard character", -0.6, 1.7)
        c.until(self.at(c, "ኤ ዴንጀር"))
        self.ev("a danger to public safety", "danger to public safety", -0.9, 1.8)
        c.until(self.at(c, "መርፌው"))
        self.play(Indicate(self.m.readout, color=C_NEG, scale_factor=1.2), run_time=max(1 / 30, min(0.8, c.left(0.7))))
        self.play(self.m.gop.animate.set_value(0), run_time=max(1 / 30, c.left(0.6)))

    def beat_ev2(self, c):
        self.show_panel(EX[2])
        c.until(self.at(c, "ተጠያቂዎቹ"))
        self.ev("the homeless themselves", "the homeless themselves", -0.8, 1.7)
        c.until(self.at(c, "ህይወታቸውን"))
        self.ev("chosen the life styles they lead", "chosen the life styles", -0.6, 1.7)
        self.play(self.m.gop.animate.set_value(0), run_time=max(1 / 30, c.left(0.6)))

    def beat_ev3(self, c):
        self.show_panel(EX[3])
        c.until(self.at(c, "ዲዘርቭ"))
        self.ev("deserve every effort", "deserve every effort", 0.8, 1.8)
        c.until(self.at(c, "ሪስፖንሲብል"))
        self.ev("responsible citizens", "responsible citizens", 0.7, 1.8)
        lbl = pill("Praise ?", C_PRA, 24).next_to(self.m.labels[3], UP, buff=0.12)
        self.play(FadeIn(lbl, scale=0.6), Indicate(self.m.readout, color=C_ACC), run_time=max(1 / 30, min(0.7, c.left(0.6))))
        self.praise_q = lbl
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_ev4(self, c):
        m = self.m
        hl = VGroup()
        c.until(self.at(c, "ባት"))
        for ph in ("Let me qualify what I just said.", "But they are not the real problem."):
            g = seek(self.panel.lines, ph)
            h = marker(g, C_CON, 0.42)
            hl.add(h)
            self.sfx("pop", -12)
            self.play(GrowFromEdge(h, LEFT), g.animate.set_color(C_CON), run_time=0.45)
        self.panel.hls.add(hl)
        c.until(self.at(c, "ለማለዘብ"))
        tag = pill("concession", C_CON, 24).next_to(self.panel, DOWN, buff=0.2)
        pos = [e for e in m.ev if e["s"] > 0]
        for e in pos:
            e["w"] = 0.3
        self.sfx("whoosh", -12)
        self.play(FadeIn(tag, shift=UP * 0.2), FadeOut(self.praise_q),
                  *[e["pin"].animate.scale(0.6).set_opacity(0.35) for e in pos],
                  m.gop.animate.set_value(0), run_time=0.6)
        self.play(m.s.animate.set_value(m.avg()), rate_func=rate_functions.ease_out_back, run_time=0.9)
        self.sfx("thud", -12)
        self.play(Indicate(m.readout, color=C_NEG, scale_factor=1.2), run_time=max(1 / 30, min(0.7, c.left(0.6))))
        self.con_tag = tag
        self.wait(max(1 / 30, c.left(0.6)))

    def beat_ev5(self, c):
        self.play(FadeOut(self.con_tag), run_time=0.25)
        self.show_panel(EX[6], 0.5)
        c.until(self.at(c, "ሲምፕሊ"))
        self.ev("simply laziness", "simply laziness", -0.9, 1.5)
        c.until(self.at(c, "ዩዝ"))
        self.ev("use the system", "use the system", -0.8, 1.5)
        c.until(self.at(c, "ኖ ሪስፖ"))
        self.ev("no responsibility at all", "no responsibility at all", -1.0, 1.5)
        c.until(self.at(c, "ቀይ ዞን"))
        m = self.m
        self.sfx("ding", -10)
        self.play(Flash(m.labels[0], color=C_NEG, line_length=0.3, num_lines=14), m.labels[0].animate.scale(1.25),
                  m.arcs[0].animate.set_fill(opacity=1), m.gop.animate.set_value(0), run_time=0.5)
        self.play(Circumscribe(m.counters[0], color=C_NEG), run_time=max(1 / 30, min(0.8, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ TikTok: four drops, chips from the top
    def beat_tt_meter(self, c):
        m = Meter(G["tt_c"], G["tt_R"], G["lab"])
        self.build_meter(m, 0.6)
        self.add(m.counters)
        spots = (("ዴንጀር", "¶1", "a danger to public safety", -0.9),
                 ("ዲዘርቭ", "¶4", "deserve every effort", 0.8),
                 ("ሌዚነስ", "¶6", "simply laziness", -0.9),
                 ("ኖ ሪስ", "¶6", "no responsibility at all", -1.0))
        prev = None
        for mk, tag, text, sc in spots:
            c.until(self.at(c, mk))
            col = C_NEG if sc < 0 else C_PRA
            q = quote_chip(tag, f"“{text}”", col, 6.2, 26).move_to([L["cx"], 3.9, 0])
            self.play(*([FadeOut(prev)] if prev is not None else []), FadeIn(q, shift=DOWN * 0.2), run_time=0.25)
            body = q[1][1]
            hls = VGroup()
            self.drop(body, text, sc, rt=1.25, src=body.get_center(), extra=hls)
            prev = VGroup(q, hls)
        c.until(self.at(c, "ቀይ ዞን"))
        self.sfx("ding", -10)
        self.play(Flash(m.labels[0], color=C_NEG, line_length=0.3, num_lines=14), m.labels[0].animate.scale(1.25),
                  m.gop.animate.set_value(0), run_time=0.5)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ why the others fail (YouTube, on the card)
    def row_chip(self, i, parts, color):
        row = self.opts[i]
        g = VGroup(*parts).arrange(RIGHT, buff=0.2)
        box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.35, height=min(row[0].height - 0.12, g.height + 0.22),
                               stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
        chip = VGroup(box, g.move_to(box))
        left_lim = row[2].get_right()[0] + 0.3
        right_lim = row[0].get_right()[0] - (0.75 if PORTRAIT else 0.85)
        if chip.width > right_lim - left_lim:
            chip.scale_to_fit_width(right_lim - left_lim)
        chip.move_to([right_lim - chip.width / 2, row[0].get_y(), 0]).set_z_index(12)
        return chip

    def beat_whyAB(self, c):
        if not PORTRAIT:   # make room under the card for the tally bar
            self.play(VGroup(self.qcard, self.answer_grp).animate.scale(0.86, about_edge=UP), run_time=0.3)
        self.play(*[self.opts[j].animate.set_opacity(1) for j in (0, 1)], run_time=0.3)
        a = self.row_chip(0, [lat("+", 26, color=C_APP, weight=BOLD), am("ለጥቂቶቹ ብቻ (¶4–5)", 24, color=INK)], C_APP)
        b = self.row_chip(1, [lat("+ +", 26, color=C_PRA, weight=BOLD), am("ለጥቂቶቹ ብቻ (¶4–5)", 24, color=INK)], C_PRA)
        self.sfx("pop", -12)
        self.play(FadeIn(a, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(b, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ጸሐፊው"))
        # tally bar: what most of the words say
        u = 0.55
        neg = VGroup(*[Square(u, fill_color=C_NEG, fill_opacity=1, stroke_color=BG, stroke_width=3) for _ in range(7)]).arrange(RIGHT, buff=0)
        pos = VGroup(*[Square(u, fill_color=C_PRA, fill_opacity=0.5, stroke_color=BG, stroke_width=3) for _ in range(2)]).arrange(RIGHT, buff=0)
        bar = VGroup(neg, pos).arrange(RIGHT, buff=0.12)
        lab = VGroup(lat("7 −", 26, color=C_NEG, weight=BOLD), bar, lat("2 +", 26, color=C_PRA, weight=BOLD)).arrange(RIGHT, buff=0.25)
        lab.next_to(self.qcard, DOWN, buff=0.22)
        if lab.get_bottom()[1] < L["sub_top"] + 0.15:
            lab.scale(0.8).next_to(self.qcard, DOWN, buff=0.12)
        self.play(FadeIn(lab[0]), LaggedStart(*[GrowFromEdge(s, LEFT) for s in neg], lag_ratio=0.15), run_time=0.9)
        self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in pos], lag_ratio=0.3), FadeIn(lab[2]), run_time=0.5)
        self.tally = lab
        self.wait(max(1 / 30, c.left(0.5)))

    def beat_whyC(self, c):
        fl = white_flag(C_APS, 0.45)
        xm = x_mark(r=0.14).move_to(fl.get_corner(UR))
        q = lat("“That group is the homeless themselves.”", 21, color=C_NEG, weight=BOLD)
        chip = self.row_chip(2, [VGroup(fl, xm), am("እሺ ማለት?", 22), MathTex(r"\rightarrow", font_size=36, color=DIM), q], C_NEG)
        self.play(self.opts[2].animate.set_opacity(1), run_time=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(chip[0]), FadeIn(chip[1][0], scale=0.5), FadeIn(chip[1][1]), run_time=0.5)
        self.play(fl.animate.shift(DOWN * 0.08), rate_func=there_and_back, run_time=0.4)
        c.until(self.at(c, "ጸሐፊው"))
        self.sfx("thud", -12)
        self.play(FadeIn(chip[1][2]), Write(q), run_time=max(0.5, min(1.4, c.left(0.6))))
        self.play(Indicate(q, color=C_NEG, scale_factor=1.06), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ exam rule
    def beat_rule(self, c, short=False):
        head = am("የፈተና ምክር" if not short else "አስታውሱ", 44, weight=BOLD, color=C_ACC)
        p1 = mini_page(3, [1], C_PRA, w=2.0)
        d1 = mini_dial(0.8)
        x1 = x_mark(r=0.22)
        l1 = am("1 ዓረፍተ ነገር", 28, weight=BOLD)
        left = VGroup(p1, VGroup(d1, x1).arrange(RIGHT, buff=0.2), l1).arrange(DOWN, buff=0.25)
        p2 = mini_page(9, [0, 2, 3, 6, 7, 8], C_NEG, w=2.0)
        p2[1][4].set_fill(C_PRA, 0.6)
        p2[1][5].set_fill(C_PRA, 0.6)
        d2 = mini_dial(-0.68)
        v2 = check_mark(r=0.22)
        l2 = am("ሙሉ ምንባቡ", 28, weight=BOLD)
        right = VGroup(p2, VGroup(d2, v2).arrange(RIGHT, buff=0.2), l2).arrange(DOWN, buff=0.25)
        vs = MathTex(r"\neq", font_size=60, color=DIM)
        rows = VGroup(left, vs, right).arrange(RIGHT, buff=0.7, aligned_edge=DOWN)
        vs.set_y(rows.get_y())
        last = VGroup(lat("tone", 40, color=C_ACC, weight=BOLD), MathTex("=", font_size=48),
                      am("የሙሉ ምንባቡ ስሜት", 36, weight=BOLD)).arrange(RIGHT, buff=0.25)
        content = VGroup(head, rows, last).arrange(DOWN, buff=0.4)
        if content.width > L["max_w"] - 0.8:
            content.scale_to_fit_width(L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        card = VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.3))
        if card.get_bottom()[1] < L["sub_top"] + 0.1:
            card.scale((card.height - (L["sub_top"] + 0.1 - card.get_bottom()[1])) / card.height, about_edge=UP)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=0.5)
        if not short:
            c.until(self.at(c, "ቶን"))
        self.play(FadeIn(left[0]), FadeIn(left[1][0]), run_time=0.4)
        self.sfx("wrong", -14)
        self.play(FadeIn(x1, scale=0.5), FadeIn(l1), FadeIn(vs), run_time=0.4)
        if not short:
            c.until(self.at(c, "ብዙዎቹ"))
        self.play(FadeIn(right[0]), FadeIn(right[1][0]), run_time=0.45)
        self.sfx("ding", -10)
        self.play(FadeIn(v2, scale=0.5), FadeIn(l2), Flash(v2, color=C_GOOD, line_length=0.2), run_time=0.4)
        self.play(FadeIn(last, shift=UP * 0.2), run_time=min(0.5, max(1 / 30, c.left(0.5))))
        self.play(Circumscribe(last[0], color=C_ACC), run_time=max(1 / 30, min(0.9, c.left(0.6))))
        self.wait(max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)


VERDICT = {"A": False, "B": False, "C": False, "D": True}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("tone",))
        self.color_stem()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "ጥያቄው"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.3), run_time=c.left(0.6))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("words1") as c:
            self.clear(c.t(0.05))
            self.beat_words1(c)
        with self.cue("words2") as c:
            self.beat_words2(c)
        with self.cue("meter") as c:
            self.beat_meter(c)
        with self.cue("ev1") as c:
            self.beat_ev1(c)
        with self.cue("ev2") as c:
            self.beat_ev2(c)
        with self.cue("ev3") as c:
            self.beat_ev3(c)
        with self.cue("ev4") as c:
            self.beat_ev4(c)
        with self.cue("ev5") as c:
            self.beat_ev5(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.qcard.restore()
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("whyAB") as c:
            self.beat_whyAB(c)
        with self.cue("whyC") as c:
            self.beat_whyC(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ስሜት ያላቸው ቃላት → tone meter",
                                "concession (¶4–5) ≠ የምንባቡ tone",
                                "ይህ ጸሐፊ → Criticism"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "ጥያቄ 3 · 'I would rather report otherwise'")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("tone",))
        self.color_stem()
        with self.cue("tt_q") as c:
            self.end_hook(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            cols = (C_APP, C_PRA, C_APS, C_NEG)
            for i, (row, mk) in enumerate(zip(self.opts, ("አፕሪ", "ፕሬይዝ", "አፒዝ", "ክሪቲ"))):
                c.until(self.at(c, mk))
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), row[2].animate.set_color(cols[i]), run_time=0.3)
            self.play(Indicate(self.q_hl, color=C_ACC, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_meter") as c:
            self.clear(0.3)
            self.beat_tt_meter(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_rule(c, short=True)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 3", 60, weight=BOLD, color=C_ACCENT)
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
