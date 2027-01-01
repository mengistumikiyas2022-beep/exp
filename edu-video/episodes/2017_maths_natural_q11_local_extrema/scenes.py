"""2017 E.C. Maths (Natural) · Question 11 — f(x) = x³ − 3x² + 3 on (−2, 3): the local minimum and the local maximum,
"respectively". f'(x) = 3x² − 6x = 3x(x − 2) = 0 at x = 0 and x = 2 (both inside the open interval);
f''(x) = 6x − 6: f''(0) = −6 < 0 → local max (0, 3), f''(2) = 6 > 0 → local min (2, −1).
Minimum first, maximum second → (2, −1) and (0, 3): answer D. B is the trap (the right points, the wrong order).

What the animation shows:
    * hook: f(x) = x³ − 3x² + 3 and two slots "local min" / "local max"; the point tiles (0, 3) and (2, −1) drop in,
      swap twice and lift out again — both slots end with "?" (nothing decided).
    * trap: rows B and D with their points under the min / max columns; an X of arrows shows the same two points
      swapped; the title becomes "ቅደም ተከተል (respectively)".
    * deriv: the graph of f on (−2, 3) (open endpoint at (3, 3), the curve leaves the bottom towards f(−2) = −17);
      each term of f is differentiated into f' (x³ → 3x², −3x² → −6x, 3 → 0), then f' = 3x(x − 2).
    * crit: a tangent line slides along the curve with live x and f'(x) readouts; it lies flat at x = 0 and x = 2
      (stamped), and the open interval (−2, 3) lights up on the x-axis: both are inside.
    * test0 / test2: f'' = 6x − 6; f''(0) = −6 < 0 → the hill is highlighted (∩) → max (0, 3);
      f''(2) = 6 > 0 → the valley (∪) → min (2, −1).
    * values: f(0) = 3 and f(2) = 8 − 12 + 3 = −1, with guides to the axes.
    * order: two numbered slots "1. local min · 2. local max"; (2, −1) then (0, 3) fly in from the graph.
    * answer D; why A, B, C fail (chips); exam tip; recap; next: Question 12.
Colour code: f / curve → teal · f' / tangent / critical points → orange · f'' / concavity → purple ·
local max → pink · local min → sky blue · trap / undecided → yellow · wrong → red.
"""
import json
import sys
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402
import soundfile as _sf  # noqa: E402

HERE = Path(__file__).resolve().parent
SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

C_F = "#2DD4BF"      # f and its graph -> teal
C_D1 = "#FB923C"     # f', the tangent slope, critical points -> orange
C_D2 = "#C084FC"     # f'', concavity -> purple
C_MAX = "#F472B6"    # local maximum -> pink
C_MIN = "#38BDF8"    # local minimum -> sky blue
C_Q = C_ACC          # trap / undecided -> yellow

VERDICT = {"A": False, "B": False, "C": False, "D": True}
RECAP = ["x = 0 → local max (0, 3)",
         "x = 2 → local min (2, −1)",
         "min መጀመሪያ → መልሱ D"]
WHY_MARKS = ("ምርጫ ኤ", "ምርጫ ቢ", "ምርጫ ሲ")

_vs.SUB_COLOURS += [(r"f″", C_D2), (r"f′", C_D1), (r"\b(local )?(maximum|max)\b", C_MAX),
                    (r"\b(local )?(minimum|min)\b", C_MIN), (r"respectively", C_Q)]


def f(x):
    return x ** 3 - 3 * x ** 2 + 3


def fp(x):
    return 3 * x ** 2 - 6 * x


def _x_low(y=-5.0):
    """where the curve leaves the bottom of the axes (f(x) = y on (−2, 0))."""
    a, b = -2.0, 0.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < y else (a, m)
    return (a + b) / 2


X_LO = _x_low()


def mt(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def ptex(parts, size):
    """MathTex from [(tex, color), ...]."""
    m = MathTex(*[t for t, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def fs(x):
    return round(x * (0.85 if PORTRAIT else 1.0))


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def phrase_onsets(path, gap=0.22, margin=2.5):
    """Phrase starts for this episode's narration. The kit's fixed -38 dB gate finds only the first onset in these
    files (they sit on a raised noise floor), so the gate is set relative to the file's own floor."""
    y, sr = _sf.read(str(path))
    if y.ndim > 1:
        y = y.mean(axis=1)
    hop = int(0.01 * sr)
    n = len(y) // hop
    r = 20 * np.log10(np.sqrt(np.mean(y[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    rs = np.convolve(r, np.ones(5) / 5, mode="same")
    body = rs[rs > -50]
    if not len(body):
        return []
    voiced = rs > np.percentile(body, 20) + margin
    out, run, prev = [], 10 ** 6, False
    for i, v in enumerate(voiced):
        if v and not prev and run * 0.01 >= gap:
            out.append(i * 0.01)
        run = 0 if v else run + 1
        prev = v
    return out


def pill(content, color, fill=C_PANEL, pad=(0.4, 0.26)):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + pad[0], height=content.height + pad[1],
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, content.move_to(box))


def row_of(parts, buff=0.2):
    return VGroup(*parts).arrange(RIGHT, buff=buff)


def pt_tile(tex, size, color=C_Q, w=None, h=None):
    t = mt(tex, size, INK)
    box = RoundedRectangle(corner_radius=0.14, width=w or t.width + 0.5, height=h or t.height + 0.34,
                           stroke_color=color, stroke_width=4, fill_color=C_CARD, fill_opacity=1)
    return VGroup(box, t.move_to(box)).set_z_index(6)


def slot_box(w, h, color):
    return RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=color, stroke_width=4,
                            fill_color=C_PANEL, fill_opacity=1)


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Natural) · Q11"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing: onsets relative to the file's floor
    def _ons(self, cid, gap=0.22):
        cache = self.__dict__.setdefault("_ons_cache", {})
        key = (cid, gap)
        if key not in cache:
            info = self.durs.get(cid)
            p = self.EPISODE / "audio" / info["file"] if info else None
            cache[key] = phrase_onsets(p, gap=gap) if p is not None and p.exists() else []
        return cache[key]

    @contextmanager
    def cue(self, cid, subtitle=True):
        with super().cue(cid, subtitle) as c:
            if cid in ("pause", "tt_pause"):      # the 3-2-1 steps on the last three onsets
                o = self._ons(cid)
                if len(o) >= 3:
                    c.onsets = o
            elif cid == "recap":                  # one tick per spoken phrase (sentence-level gaps)
                o = self._ons(cid, 0.5)
                c.onsets = o[:3] if len(o) >= 3 else [c.dur * fr for fr in (0.02, 0.33, 0.6)]
            elif cid == "outro":
                c.onsets = [self.at(c, m, 0.0) for m in ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም")]
            yield c

    def at(self, c, marker, early=0.08):
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(marker)
        if i < 0:
            print(f"[q11] WARNING: marker {marker!r} not in cue {c.id}", flush=True)
            i = 0
        t = c.dur * i / max(1, len(tts))
        ons = self._ons(c.id)
        if ons:
            near = min(ons, key=lambda o: abs(o - t))
            if abs(near - t) < 0.7:
                t = near
        return max(0.0, t - early)

    def on(self, c, k, frac, early=0.1, gap=0.22):
        """start of the k-th detected onset of cue c (fallback: a fraction of the cue), minus `early`."""
        o = self._ons(c.id, gap)
        t = o[k] if k < len(o) else frac * c.dur
        return max(0.0, t - early)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def step(self, c, rt):
        """a run_time that never runs past the voice."""
        return max(FPS, min(rt, c.left(0.6)))

    # ------------------------------------------------------------------ the graph of f on (−2, 3)
    def build_graph(self):
        if PORTRAIT:
            ax = Axes(x_range=[-3, 3.5, 1], y_range=[-5, 4.5, 1], x_length=6.2, y_length=4.5,
                      axis_config=dict(color=DIM, stroke_width=3, include_tip=False, tick_size=0.06))
            ax.move_to([L["cx"], 2.75, 0])
        else:
            ax = Axes(x_range=[-3, 3.5, 1], y_range=[-5, 4.5, 1], x_length=6.4, y_length=5.7,
                      axis_config=dict(color=DIM, stroke_width=3, include_tip=False, tick_size=0.06))
            ax.move_to([-3.45, 0.3, 0])
        ls = fs(26)
        xl = {}
        for v, side in ((-2, DOWN), (-1, UP), (1, DOWN), (2, UP), (3, DOWN)):   # never on the curve's side
            xl[v] = mt(str(v) if v >= 0 else "-%d" % -v, ls, DIM).next_to(ax.c2p(v, 0), side, buff=0.12)
            if v < 0:
                xl[v].shift(LEFT * (0.06 if v == -2 else 0.2))   # −1 sits above the axis, left of the curve
        yl = VGroup(*[mt(str(v) if v >= 0 else "-%d" % -v, ls, DIM).next_to(ax.c2p(0, v), LEFT, buff=0.12)
                      for v in (-4, -2, 2, 4)])
        tx = mt("x", fs(32), DIM).next_to(ax.x_axis.get_right(), UP, buff=0.1)
        ty = mt("y", fs(32), DIM).next_to(ax.y_axis.get_top(), RIGHT, buff=0.1)
        curve = ax.plot(f, x_range=[X_LO, 3, 0.01], color=C_F, stroke_width=5).set_z_index(3)
        end = Circle(radius=0.1, stroke_color=C_F, stroke_width=4, fill_color=BG, fill_opacity=1)
        end.move_to(ax.c2p(3, 3)).set_z_index(7)
        low = mt(r"\downarrow\ f(-2)=-17", fs(24), DIM).next_to(ax.c2p(X_LO, -5), LEFT, buff=0.12)
        low.align_to(ax.c2p(X_LO, -5), DOWN)
        fl = mt("f", fs(34), C_F).next_to(ax.c2p(2.75, f(2.75)), RIGHT, buff=0.14)
        self.ax, self.xl = ax, xl
        self.gr = dict(ax=ax, xl=VGroup(*xl.values()), yl=yl, tx=tx, ty=ty, curve=curve, end=end, low=low, fl=fl)
        self.pnl_shown = []
        self.stamps = {}
        return self.gr

    def graph_in(self, rt_axes, rt_curve, extra=()):
        g = self.build_graph()
        self.play(Create(g["ax"]), FadeIn(g["xl"]), FadeIn(g["yl"]), FadeIn(g["tx"]), FadeIn(g["ty"]), *extra,
                  run_time=rt_axes)
        self.sfx("whoosh", -14)
        self.play(Create(g["curve"]), run_time=rt_curve)
        self.play(FadeIn(g["end"], scale=0.5), FadeIn(g["low"]), FadeIn(g["fl"]), run_time=0.3)

    def pp(self, x, y=None):
        return self.ax.c2p(x, f(x) if y is None else y)

    # ------------------------------------------------------------------ the formula panel beside / under the graph
    def place_panel(self, g):
        if PORTRAIT:
            fit(g, 6.2)
            if g.height > 2.55:
                g.scale_to_fit_height(2.55)
            return g.move_to([L["cx"], -0.95, 0])
        fit(g, 5.9)
        if g.height > 5.2:
            g.scale_to_fit_height(5.2)
        return g.move_to([3.55, 0.35, 0])

    def clear_panel(self, rt=0.3):
        shown = [m for m in getattr(self, "pnl_shown", []) if m is not None]
        self.drop(*shown, rt=rt)
        self.pnl_shown = []

    def show(self, *parts, rt=0.45, shift=UP * 0.15):
        self.play(*[FadeIn(p, shift=shift) for p in parts], run_time=rt)
        self.pnl_shown += list(parts)

    # ------------------------------------------------------------------ hook: which is the min, which the max?
    def beat_hook(self, c):
        if PORTRAIT:
            ty, tiles_y, slots_y, sw, sh, gap, ts = 4.6, 2.55, 0.75, 2.75, 1.25, 0.55, 46
        else:
            ty, tiles_y, slots_y, sw, sh, gap, ts = 2.85, 1.2, -0.95, 3.3, 1.35, 1.2, 56
        cx = L["cx"]
        title = mt("f(x)=x^3-3x^2+3", fs(62) if not PORTRAIT else 54, C_F).move_to(P(cx, ty))
        xs = (cx - (sw + gap) / 2, cx + (sw + gap) / 2)
        slots = [slot_box(sw, sh, col).move_to(P(x, slots_y)) for x, col in zip(xs, (C_MIN, C_MAX))]
        heads = [lat(t, 34 if not PORTRAIT else 28, color=col, weight=BOLD).next_to(s, UP, buff=0.16)
                 for t, col, s in zip(("local min", "local max"), (C_MIN, C_MAX), slots)]
        comma = lat(",", 60, color=DIM, weight=BOLD).move_to(P(cx, slots_y - 0.2))
        tp = pt_tile(r"(0,\,3)", ts).move_to(P(xs[0], tiles_y))
        tq = pt_tile(r"(2,\,-1)", ts).move_to(P(xs[1], tiles_y))
        self.sfx("whoosh", -12)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=min(0.8, c.t(0.1)))
        c.until(self.on(c, 2, 0.32))                     # "የትኛው ነጥብ …"
        self.sfx("pop", -12)
        self.play(*[FadeIn(m) for m in slots + heads], FadeIn(comma), FadeIn(tp, shift=DOWN * 0.3),
                  FadeIn(tq, shift=DOWN * 0.3), run_time=0.5)
        c.until(self.on(c, 4, 0.52))                     # "ሚኒመም"
        self.sfx("thud", -16)
        self.play(tp.animate.move_to(slots[0]), tq.animate.move_to(slots[1]), run_time=0.35)
        c.until(self.on(c, 5, 0.65))                     # "የትኛውስ"
        for _ in range(2):
            self.sfx("whoosh", -16)
            a, b = tp.get_center(), tq.get_center()
            self.play(tp.animate.move_to(b), tq.animate.move_to(a), run_time=0.42, path_arc=-PI * 0.6)
        self.play(tp.animate.move_to(P(xs[0], tiles_y)), tq.animate.move_to(P(xs[1], tiles_y)), run_time=0.3)
        qs = [lat("?", 72 if not PORTRAIT else 60, color=C_Q, weight=BOLD).move_to(s) for s in slots]
        self.sfx("pop", -10)
        self.play(*[FadeIn(q, scale=0.5) for q in qs], run_time=self.step(c, 0.3))
        self.play(*[Wiggle(q) for q in qs], run_time=self.step(c, 0.7))
        self.hook = VGroup(title, *slots, *heads, comma, tp, tq, *qs)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("respectively",))

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.55))
        self.tail(c)

    def beat_q2(self, c):
        c.until(self.on(c, 2, 0.72, 0.15, gap=0.5))      # "በቅደም ተከተል"
        self.beat_highlight_word(c, frac=0.15)

    def beat_opts(self, c, idxs):
        """first option at the start, the second at the cue's sentence break (gap-0.5 onset 1)."""
        for i, t in zip(idxs, (0.0, self.on(c, 1, 0.52, 0.08, gap=0.5))):
            c.until(t)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ trap: B and D, the same points swapped (YouTube)
    def beat_trap(self, c):
        title = am("ወጥመዱ", 50, weight=BOLD, color=C_BAD).move_to(P(0, 3.15))
        xs, ys, sw, sh = (-0.6, 2.9), (0.95, -1.35), 2.7, 1.05
        heads = VGroup(*[lat(t, 34, color=col, weight=BOLD).move_to(P(x, 2.2))
                         for t, col, x in zip(("local min", "local max"), (C_MIN, C_MAX), xs)])
        rows = {}
        for letter, y, pts in (("B", ys[0], (r"(0,\,3)", r"(2,\,-1)")), ("D", ys[1], (r"(2,\,-1)", r"(0,\,3)"))):
            tag = lat(letter, 56, color=C_ACCENT, weight=BOLD)
            tag_box = RoundedRectangle(corner_radius=0.16, width=1.05, height=1.05, stroke_color=C_ACCENT,
                                       stroke_width=4, fill_color=C_PANEL, fill_opacity=1).move_to(P(-3.55, y))
            tag.move_to(tag_box)
            boxes = [slot_box(sw, sh, DIM).move_to(P(x, y)) for x in xs]
            tiles = [mt(t, 54, INK).move_to(b).set_z_index(6) for t, b in zip(pts, boxes)]
            comma = lat(",", 56, color=DIM, weight=BOLD).move_to(P((xs[0] + xs[1]) / 2, y - 0.2))
            rows[letter] = dict(tag=VGroup(tag_box, tag), boxes=boxes, tiles=tiles, comma=comma)
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        c.until(self.on(c, 1, 0.25))                     # "ምርጫ ቢ እና ዲ"
        self.sfx("pop", -12)
        self.play(FadeIn(heads, shift=DOWN * 0.15),
                  *[FadeIn(m, shift=RIGHT * 0.2) for r in rows.values() for m in (r["tag"], *r["boxes"], r["comma"])],
                  run_time=0.6)
        self.play(*[FadeIn(t, scale=0.7) for r in rows.values() for t in r["tiles"]], run_time=0.45)
        c.until(self.on(c, 3, 0.43))                     # "… ነጥቦች አሏቸው"
        b, d = rows["B"], rows["D"]
        arrows = VGroup(*[Arrow(b["boxes"][i].get_bottom(), d["boxes"][1 - i].get_top(), buff=0.08, color=C_Q,
                                stroke_width=6, max_tip_length_to_length_ratio=0.12).set_z_index(5) for i in (0, 1)])
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]),
                  *[r["boxes"][i].animate.set_stroke(C_Q, width=5) for r in (b, d) for i in (0, 1)], run_time=0.7)
        self.play(*[Indicate(t, color=C_Q, scale_factor=1) for r in (b, d) for t in r["tiles"]], run_time=0.6)
        c.until(self.on(c, 4, 0.65))                     # "የሚለያዩት በቅደም ተከተል ብቻ ነው"
        t2 = VGroup(am("ወጥመዱ፦", 46, weight=BOLD, color=C_BAD), am("ቅደም ተከተል", 46, weight=BOLD, color=C_Q),
                    lat("(respectively)", 38, color=C_Q, weight=BOLD)).arrange(RIGHT, buff=0.25).move_to(P(0, 3.15))
        nums = VGroup(*[lat(f"{k}.", 34, color=col, weight=BOLD).next_to(h, LEFT, buff=0.12)
                        for k, h, col in ((1, heads[0], C_MIN), (2, heads[1], C_MAX))])
        self.sfx("pop", -10)
        self.play(ReplacementTransform(title, t2), FadeIn(nums, shift=RIGHT * 0.15), run_time=0.5)
        self.play(Circumscribe(VGroup(heads, nums), color=C_Q, buff=0.12), run_time=self.step(c, 1.0))
        self.tail(c)

    # ------------------------------------------------------------------ deriv: f → f' term by term (YouTube)
    def beat_deriv(self, c):
        s = 56 if not PORTRAIT else 46
        l1 = ptex([("f(x)=", C_F), ("x^3", INK), ("-3x^2", INK), ("+3", INK)], s)
        l2 = ptex([("f'(x)=", C_D1), ("3x^2", C_D1), ("-6x", C_D1), ("+0", DIM)], s)
        l3 = ptex([("=", C_D1), ("3x", C_D1), ("(x-2)", C_D1)], s)
        grp = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        l2.align_to(l1, LEFT)
        l3.next_to(l2, DOWN, buff=0.55).align_to(l2[1], LEFT).shift(LEFT * (l3[0].width + 0.12))
        self.place_panel(grp)
        self.graph_in(0.5, 0.8, extra=[FadeIn(l1, shift=UP * 0.15)])
        self.pnl_shown.append(l1)
        c.until(self.on(c, 1, 0.13))                     # "ሶስት ኤክስ ስኩዌር"
        self.sfx("pop", -14)
        self.play(FadeIn(l2[0], shift=UP * 0.15), TransformFromCopy(l1[1], l2[1], path_arc=-0.5), run_time=0.7)
        c.until(self.on(c, 4, 0.3))                      # "ሲቀነስ ስድስት ኤክስ"
        self.sfx("pop", -14)
        self.play(TransformFromCopy(l1[2], l2[2], path_arc=-0.5), TransformFromCopy(l1[3], l2[3], path_arc=-0.5),
                  run_time=0.7)
        self.pnl_shown += list(l2)
        c.until(self.on(c, 7, 0.51))                     # "ይህም …"
        self.sfx("pop", -12)
        self.play(FadeIn(l3[0]), FadeIn(l3[1], shift=UP * 0.15), run_time=0.5)
        c.until(self.on(c, 10, 0.72))                    # "… ኤክስ ሲቀነስ ሁለት"
        self.play(FadeIn(l3[2], shift=UP * 0.15), run_time=0.45)
        self.pnl_shown += list(l3)
        self.sfx("ding", -14)
        self.play(Circumscribe(VGroup(l2[0], l3), color=C_D1, buff=0.12), run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ crit: the tangent lies flat at x = 0 and x = 2
    def crit_row(self, size):
        return ptex([("f'(x)=", C_D1), ("3x(x-2)", C_D1), ("=0", C_D1)], size)

    def stamp(self, x0, rt=0.4):
        """a flat orange tangent at (x0, f(x0)), a dashed guide to the axis and the x value lit on the axis."""
        p = self.pp(x0)
        seg = Line(p + LEFT * 0.65, p + RIGHT * 0.65, color=C_D1, stroke_width=6).set_z_index(5)
        guide = DashedLine(self.pp(x0, 0), p, color=C_D1, stroke_width=2.5, dash_length=0.07, stroke_opacity=0.7)
        ad = Dot(self.pp(x0, 0), radius=0.08, color=C_D1).set_z_index(7)
        anims = [Create(seg), Create(guide), FadeIn(ad, scale=0.5),
                 Flash(p, color=C_D1, line_length=0.16, num_lines=10, flash_radius=0.3)]
        if x0 == 0:
            lab = mt("0", fs(28), C_D1).next_to(self.pp(0, 0), DL, buff=0.08)
            anims.append(FadeIn(lab))
        else:
            lab = self.xl[x0]
            anims.append(lab.animate.set_color(C_D1))
        self.sfx("ding", -14)
        self.play(*anims, run_time=rt)
        self.stamps[x0] = VGroup(seg, guide, ad, lab)

    def beat_crit(self, c):
        s = 52 if not PORTRAIT else 44
        row = self.crit_row(s)
        xT = ValueTracker(-0.9)
        S = ValueTracker(fp(-0.9))
        S.add_updater(lambda m: m.set_value(fp(xT.get_value())))
        self.add(S)
        rx = self.readout("x", xT, "", decimals=1, color=INK, size=s - 6)
        rs = self.readout("f'(x)", S, "", decimals=1, color=C_D1, size=s - 6)
        ros = VGroup(rx, rs).arrange(RIGHT, buff=0.8)
        res = VGroup(ptex([("x=0,\\ 2", C_D1), (r"\in(-2,\,3)", C_Q)], s), check_mark(r=0.22)).arrange(RIGHT, buff=0.25)
        grp = VGroup(row, ros, res).arrange(DOWN, buff=0.6)
        self.place_panel(grp)
        ros.set_x(grp.get_x())
        ax = self.ax

        def tangent():
            x0 = xT.get_value()
            p, q = ax.c2p(x0, f(x0)), ax.c2p(x0 + 1, f(x0) + fp(x0))
            d = (q - p) / np.linalg.norm(q - p)
            return VGroup(Line(p - d * 1.0, p + d * 1.0, color=C_D1, stroke_width=5),
                          Dot(p, radius=0.08, color=C_D1)).set_z_index(6)
        tan = always_redraw(tangent)
        old = [m for m in self.pnl_shown]
        self.play(*[FadeOut(m) for m in old], FadeIn(row, shift=UP * 0.15), FadeIn(tan), FadeIn(ros),
                  run_time=0.5)
        self.remove(*old)
        self.pnl_shown = [row]
        self.tan, self.ros, self.S = tan, ros, S
        t0 = self.on(c, 2, 0.37, 0.35)                   # "ኤክስ ዜሮ"
        self.play(xT.animate.set_value(0.0), run_time=max(0.8, t0 - c.elapsed), rate_func=smooth)
        self.stamp(0)
        t2 = self.on(c, 4, 0.51, 0.3)                    # "… ሁለት ሲሆን"
        self.play(xT.animate.set_value(2.0), run_time=max(0.7, t2 - c.elapsed), rate_func=smooth)
        self.stamp(2)
        c.until(self.on(c, 5, 0.63))                     # "ሁለቱም ክፍተቱ ውስጥ ናቸው"
        band = Line(self.pp(-2, 0), self.pp(3, 0), color=C_Q, stroke_width=12, stroke_opacity=0.45).set_z_index(1)
        pl = mt("(", fs(46), C_Q).move_to(self.pp(-2, 0))
        pr = mt(")", fs(46), C_Q).move_to(self.pp(3, 0))
        self.sfx("pop", -12)
        self.play(Create(band), FadeIn(pl, scale=0.6), FadeIn(pr, scale=0.6), run_time=0.6)
        self.show(res, rt=0.45)
        self.band = VGroup(band, pl, pr)
        self.play(*[Flash(self.stamps[k][2], color=C_Q, line_length=0.14, num_lines=10, flash_radius=0.25)
                    for k in (0, 2)], run_time=self.step(c, 0.6))
        self.tail(c)

    def beat_tt_crit(self, c):
        """TikTok: the graph, f' = 3x(x − 2) = 0 and both flat tangents in one short cue."""
        row = self.crit_row(50)
        self.place_panel(row)
        self.graph_in(0.45, 0.7, extra=[FadeIn(row, shift=UP * 0.15)])
        self.pnl_shown.append(row)
        c.until(self.at(c, "በዜሮና", 0.2))
        self.stamp(0, rt=0.35)
        c.until(self.at(c, "በሁለት", 0.15))
        self.stamp(2, rt=0.35)
        self.tail(c)

    # ------------------------------------------------------------------ second-derivative test at x = 0 and x = 2
    def hill(self, a, b):
        return self.ax.plot(f, x_range=[a, b, 0.01], color=C_D2, stroke_width=16,
                            stroke_opacity=0.6).set_z_index(2)

    def pt_label(self, which):
        if which == "max":
            g = row_of([lat("max", fs(32), color=C_MAX, weight=BOLD), mt(r"(0,\,3)", fs(40), C_MAX)], 0.14)
            g.next_to(self.pp(0), UP, buff=0.24)
        else:
            g = row_of([lat("min", fs(32), color=C_MIN, weight=BOLD), mt(r"(2,\,-1)", fs(40), C_MIN)], 0.14)
            g.next_to(self.pp(2), DOWN, buff=0.3)
        bg = BackgroundRectangle(g, color=BG, fill_opacity=0.85, buff=0.06)
        return VGroup(bg, g).set_z_index(9)

    def beat_test0(self, c):
        s = 50 if not PORTRAIT else 48
        l0 = ptex([("f''(x)=", C_D2), ("6x-6", C_D2)], s)
        l1 = ptex([("f''(0)=-6", C_D2), ("<0", C_BAD), (r"\ \Rightarrow\ \cap", C_D2)], s)
        l2 = ptex([("f''(2)=12-6=6", C_D2), (">0", C_GOOD), (r"\ \Rightarrow\ \cup", C_D2)], s)
        grp = VGroup(l0, l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        self.place_panel(grp)
        self.test_rows = (l1, l2)
        self.drop(getattr(self, "tan", None), getattr(self, "ros", None), getattr(self, "band", None),
                  *self.pnl_shown, rt=0.3)
        if getattr(self, "S", None) is not None:
            self.S.clear_updaters()
        self.tan = self.ros = self.band = self.S = None
        self.pnl_shown = []
        c.until(self.on(c, 0, 0.02))
        self.play(Write(l0), run_time=min(1.2, c.t(0.12)))
        self.pnl_shown.append(l0)
        c.until(self.on(c, 5, 0.58))                     # "በዜሮ ላይ አሉታዊ"
        h0 = self.hill(-0.62, 0.62)
        self.sfx("pop", -12)
        self.play(FadeIn(l1[0], shift=UP * 0.15), Create(h0), run_time=0.55)
        self.play(FadeIn(l1[1:], shift=LEFT * 0.15), run_time=0.35)
        self.pnl_shown.append(l1)
        c.until(self.on(c, 6, 0.81))                     # "ማክሲመም ነው"
        dot = Dot(self.pp(0), radius=0.12, color=C_MAX).set_z_index(8)
        lab = self.pt_label("max")
        self.sfx("ding", -12)
        self.play(FadeIn(dot, scale=0.4), FadeIn(lab, shift=DOWN * 0.15),
                  Flash(self.pp(0), color=C_MAX, line_length=0.2, num_lines=12, flash_radius=0.35), run_time=0.5)
        self.lab_max, self.dot_max, self.h0 = lab, dot, h0
        self.tail(c)

    def beat_test2(self, c):
        l2 = self.test_rows[1]
        h2 = self.hill(1.38, 2.62)
        c.until(self.on(c, 0, 0.01))
        self.sfx("pop", -12)
        self.play(FadeIn(l2[0], shift=UP * 0.15), Create(h2), run_time=0.6)
        c.until(self.on(c, 1, 0.27))                     # "አዎንታዊ ስድስት"
        self.play(FadeIn(l2[1:], shift=LEFT * 0.15), run_time=0.4)
        self.pnl_shown.append(l2)
        c.until(self.on(c, 2, 0.63))                     # "… ሚኒመም ነው"
        dot = Dot(self.pp(2), radius=0.12, color=C_MIN).set_z_index(8)
        lab = self.pt_label("min")
        self.sfx("ding", -12)
        self.play(FadeIn(dot, scale=0.4), FadeIn(lab, shift=UP * 0.15),
                  Flash(self.pp(2), color=C_MIN, line_length=0.2, num_lines=12, flash_radius=0.35), run_time=0.5)
        self.lab_min, self.dot_min, self.h2 = lab, dot, h2
        self.tail(c)

    # ------------------------------------------------------------------ values: f(0) and f(2) (YouTube)
    def beat_values(self, c):
        s = 52
        v1 = ptex([("f(0)=", C_F), ("0-0+3", INK), ("=3", C_MAX)], s)
        v2 = ptex([("f(2)=", C_F), ("8-12+3", INK)], s)
        v3 = ptex([("=-1", C_MIN)], s)
        grp = VGroup(v1, v2, v3).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        v3.next_to(v2, RIGHT, buff=0.15)
        self.place_panel(grp)
        self.clear_panel(rt=0.3)
        c.until(self.on(c, 0, 0.02))
        self.show(v1[0], v1[1], rt=0.5)
        c.until(self.on(c, 2, 0.16))                     # "ሶስት ነው"
        self.sfx("pop", -12)
        self.show(v1[2], rt=0.35, shift=LEFT * 0.15)
        self.play(Indicate(self.lab_max, color=WHITE, scale_factor=1), Flash(self.pp(0), color=C_MAX,
                                                                              line_length=0.18, flash_radius=0.3),
                  run_time=0.5)
        c.until(self.on(c, 3, 0.29))                     # "ኤፍ ኦፍ ሁለት"
        self.show(v2[0], rt=0.4)
        c.until(self.on(c, 6, 0.4))                      # "ስምንት …"
        self.show(v2[1], rt=0.5)
        c.until(self.on(c, 10, 0.77))                    # "አሉታዊ አንድ ነው"
        gx = DashedLine(self.pp(2, 0), self.pp(2), color=C_MIN, stroke_width=2.5, dash_length=0.07)
        gy = DashedLine(self.pp(0, -1), self.pp(2), color=C_MIN, stroke_width=2.5, dash_length=0.07)
        y1 = mt("-1", fs(26), C_MIN).next_to(self.pp(0, -1), LEFT, buff=0.12)
        self.sfx("ding", -12)
        self.show(v3, rt=0.4, shift=LEFT * 0.15)
        self.play(Create(gx), Create(gy), FadeIn(y1),
                  Indicate(self.lab_min, color=WHITE, scale_factor=1), run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ order: minimum first, maximum second (YouTube)
    def beat_order(self, c):
        head = lat("respectively", 44, color=C_Q, weight=BOLD)
        sw, sh = 2.55, 1.15
        slots, heads, qs = [], [], []
        for k, (t, col) in enumerate((("1. local min", C_MIN), ("2. local max", C_MAX))):
            b = slot_box(sw, sh, col)
            slots.append(b)
            heads.append(lat(t, 30, color=col, weight=BOLD))
            qs.append(lat("?", 50, color=DIM, weight=BOLD))
        cols = [VGroup(h, b).arrange(DOWN, buff=0.16) for h, b in zip(heads, slots)]
        row = VGroup(*cols).arrange(RIGHT, buff=0.45)
        grp = VGroup(head, row).arrange(DOWN, buff=0.5)
        self.place_panel(grp)
        for q, b in zip(qs, slots):
            q.move_to(b)
        self.clear_panel(rt=0.3)
        self.show(head, *cols, *qs, rt=0.45)
        fills = []
        for lab, k, mk in ((self.lab_min, 0, "ሚኒመሙን"), (self.lab_max, 1, "ማክሲመሙን")):
            c.until(self.at(c, mk, 0.15))
            src = lab[1][1]
            tgt = mt(r"(2,\,-1)" if k == 0 else r"(0,\,3)", 50, C_MIN if k == 0 else C_MAX).move_to(slots[k])
            self.sfx("whoosh", -12)
            self.play(TransformFromCopy(src, tgt, path_arc=-0.6), FadeOut(qs[k]),
                      slots[k].animate.set_fill(C_CARD, 1), run_time=0.65)
            self.remove(qs[k])
            fills.append(tgt)
            self.pnl_shown.append(tgt)
        self.play(Circumscribe(VGroup(*slots, *fills), color=C_Q, buff=0.1), run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal (YouTube)
    def beat_why(self, c):
        o = self.opts
        sz = 24
        m = sz + 8
        chips = {
            "A": [mt(r"x=-2\notin(-2,\,3)", m, C_BAD), lat("·", sz, color=DIM), mt(r"f(-2)=-17", m, INK)],
            "B": [lat("max", sz, color=C_MAX, weight=BOLD), lat("·", sz, color=DIM),
                  lat("min", sz, color=C_MIN, weight=BOLD), am("ቅደም ተከተሉ ተገልብጧል", sz, color=INK, weight=BOLD)],
            "C": [mt(r"x=3,\ -2\notin(-2,\,3)", m, C_BAD)],
        }
        for n, L_ in enumerate(("A", "B", "C")):
            i = "ABCD".index(L_)
            c.until(self.at(c, WHY_MARKS[n], 0.05))
            chip = self.row_chip(i, chips[L_], C_BAD, cover=0.6 if PORTRAIT else 0.0)
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(0.75), FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ tip cards
    def rule_rows(self, sz):
        r_max = row_of([mt("f''<0", 50, C_D2), mt(r"\Rightarrow\ \cap", 50, C_D2), lat("max", sz, color=C_MAX,
                                                                                         weight=BOLD)], 0.25)
        r_min = row_of([mt("f''>0", 50, C_D2), mt(r"\Rightarrow\ \cup", 50, C_D2), lat("min", sz, color=C_MIN,
                                                                                         weight=BOLD)], 0.25)
        return r_max, r_min

    def beat_tip(self, c):
        sz = 36
        r1 = row_of([am("1.", sz, weight=BOLD), mt("f'(x)=0", 50, C_D1), mt(r"\Rightarrow", 46),
                     lat("critical points", sz, color=C_D1, weight=BOLD)], 0.25)
        r_max, r_min = self.rule_rows(sz)
        r2 = row_of([am("2.", sz, weight=BOLD), r_max, lat("·", sz, color=DIM), r_min], 0.3)
        r3 = row_of([am("3.", sz, weight=BOLD), lat("respectively", sz, color=C_Q, weight=BOLD),
                     mt(r"\Rightarrow", 46), am("ቅደም ተከተሉን ጠብቁ", sz, weight=BOLD)], 0.25)
        g = self.card("የፈተና ምክር", [r1, r2, r3])
        box, content = g
        for r in (r1, r2, r3):
            r.align_to(content, LEFT)
        for r in content[1:]:
            r.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for r, t in zip((r1, r2, r3), (self.on(c, 1, 0.19, 0.15), self.on(c, 3, 0.42, 0.15),
                                        self.on(c, 4, 0.7, 0.15))):
            c.until(t)
            self.sfx("pop", -12)
            self.play(r.animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(r3, color=C_Q, buff=0.08), run_time=self.step(c, 0.9))
        self.tail(c)

    def beat_tt_tip(self, c):
        r_max, r_min = self.rule_rows(36)
        g = self.card("አስታውሱ", [r_max, r_min])
        box, content = g
        for r in content[1:]:
            r.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for r, t in zip((r_max, r_min), (self.on(c, 1, 0.23, 0.15), self.on(c, 3, 0.65, 0.15))):
            c.until(t)
            self.sfx("pop", -12)
            self.play(r.animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(r_max, color=C_MAX, buff=0.08), run_time=self.step(c, 0.9))
        self.tail(c)


def _cta(scene, c, qno):
    nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat(f"Question {qno}", 60, weight=BOLD, color=C_ACCENT)
                 ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
    icons = scene.cta_icons().next_to(nxt, DOWN, buff=1.0)
    scene.sfx("whoosh", -10)
    scene.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
    scene.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
    scene.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))


# =============================================================== YouTube 16:9
class YouTube(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c, frac=0.6)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts1") as c:
            self.beat_opts(c, (0, 1))
        with self.cue("opts2") as c:
            self.beat_opts(c, (2, 3))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.clear(c.t(0.04))
            self.beat_trap(c)
        with self.cue("deriv") as c:
            self.clear(c.t(0.04))
            self.beat_deriv(c)
        with self.cue("crit") as c:
            self.beat_crit(c)
        with self.cue("test0") as c:
            self.beat_test0(c)
        with self.cue("test2") as c:
            self.beat_test2(c)
        with self.cue("values") as c:
            self.beat_values(c)
        with self.cue("order") as c:
            self.beat_order(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 12, "grouped frequency table · class midpoint")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.play(Circumscribe(self.q_hl, color=C_BAD, buff=0.06), run_time=self.step(c, 0.8))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_crit") as c:
            self.clear(c.t(0.04))
            self.beat_tt_crit(c)
        with self.cue("test0") as c:
            self.beat_test0(c)
        with self.cue("test2") as c:
            self.beat_test2(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            _cta(self, c, 12)
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
