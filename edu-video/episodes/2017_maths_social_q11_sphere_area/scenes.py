"""2017 E.C. Maths (Social) · Question 11 — how much leather (cm²) makes a spherical ball of radius 25 cm?
Leather = the ball's outer surface = surface area of a sphere, S = 4πr² = 4π · 25² = 4π · 625 = 2500π cm² (answer B).
A = 625π is one great-circle disc (πr²), C = 100π is 4πr (r not squared), D "1250 sphere" has no π
(1250π = 2πr² would be only half the ball).

What the animation shows:
    * hook: a stitched leather ball with a pink radius "r = 25 cm", "ቆዳ = ? cm²" and two identical tiles
      625π · 2500π with a "?" between them (neither singled out).
    * trap (A): the ball's equator (its great circle) lights blue and slides out as a flat disc; πr² = π·25² = 625π,
      tag A; then the ball's whole skin is traced in teal: does one flat circle cover all of that?
    * surface: the skin (teal ring) vs the inside (dimmed): leather = surface area ✓, volume ✗.
    * formula: S = 4πr²; four blue great-circle discs fly out of the ball's equator: S = 4 × πr².
    * orange: the classic peel activity: four empty circles the size of the orange's great circle fill up with peel
      pieces, one by one, while the orange is left bare.
    * calc: r = 25 → r² = 625; each disc is 625π (the trap value!); ×4: the discs light teal one by one with a live
      readout S = 625π → 1250π → 1875π → 2500π; S = 2500π cm² boxed.
    * approx: 2500π ≈ 7854 cm², drawn to scale: a leather sheet ≈ 88.6 cm × 88.6 cm next to the 50 cm ball.
    * answer B, why A / C / D fail (chips), exam tip (surface area vs volume), recap, next: Question 12.
Colour code: radius r → pink · great circle / πr² → sky blue · whole surface 4πr² → teal · volume → purple ·
leather → tan/brown · orange peel → orange · trap / wrong → red.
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

C_R = "#F472B6"       # radius r -> pink
C_DISC = "#38BDF8"    # great circle, πr² -> sky blue
C_S = "#2DD4BF"       # whole surface area 4πr² -> teal
C_VOL = "#C084FC"     # volume -> purple
C_LEA = "#C8874E"     # leather (light)
C_LEA2 = "#7A4A22"    # leather (dark)
C_STITCH = "#F5E6C8"  # stitching
C_ORG = "#F59E0B"     # orange peel
C_FLESH = "#FDE68A"   # peeled orange

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["የኳስ ገጽ = 4πr²",
         "4π × 625 = 2500π",
         "መልሱ B"]
WHY_MARKS = ("ኤ የአንድ", "ሲ ራዲየሱን", "ዲ ፓይ")

_vs.SUB_COLOURS += [(r"4πr²|surface area", C_S), (r"πr²(?! =)", C_DISC), (r"\bvolume\b", C_VOL)]


def mt(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def ptex(parts, size):
    """MathTex from [(tex, color), ...]."""
    m = MathTex(*[t for t, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def row_of(parts, buff=0.2):
    return VGroup(*parts).arrange(RIGHT, buff=buff)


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


# ---------------------------------------------------------------------------------------------------- drawings
def leather_ball(R, center):
    """a stitched leather ball: body (gradient), two curved seams with white stitching, a soft shine."""
    c = P(*center[:2])
    body = Circle(radius=R, stroke_color=C_LEA2, stroke_width=3).move_to(c)
    body.set_fill(C_LEA, opacity=1).set_sheen(-0.45, DR)
    eq = ArcBetweenPoints(c + LEFT * R * 0.99, c + RIGHT * R * 0.99, angle=PI / 5)          # front equator seam
    mer = ArcBetweenPoints(c + UP * R * 0.99, c + DOWN * R * 0.99, angle=-PI / 4)          # front meridian seam
    seams = VGroup(*[VGroup(s.copy().set_stroke(C_LEA2, 5),
                            DashedVMobject(s.copy().set_stroke(C_STITCH, 2.2), num_dashes=22, dashed_ratio=0.55))
                     for s in (eq, mer)])
    shine = Ellipse(width=0.5 * R, height=0.28 * R, stroke_width=0, fill_color=WHITE, fill_opacity=0.22)
    shine.rotate(PI / 5).move_to(c + UL * 0.45 * R)
    g = VGroup(body, seams, shine)
    g.R, g.c, g.body = R, c, body
    return g


def equator_disc(ball, opacity=0.55):
    """the ball's great circle seen slightly from above (flat ellipse through the centre)."""
    e = Ellipse(width=2 * ball.R, height=0.5 * ball.R, stroke_color=C_DISC, stroke_width=4, fill_color=C_DISC,
                fill_opacity=opacity)
    return e.move_to(ball.c).set_z_index(3)


def radius_arrow(ball, label=r"r", size=36, above=True):
    c = ball.c
    ln = Line(c, c + RIGHT * ball.R, color=C_R, stroke_width=6).set_z_index(5)
    dot = Dot(c, radius=0.07, color=C_R).set_z_index(6)
    lab = mt(label, size, C_R)
    lab.next_to(ln, UP if above else DOWN, buff=0.1)
    bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.85, buff=0.05)
    return VGroup(ln, dot, VGroup(bg, lab).set_z_index(6))


def flat_disc(R, center, label=None, size=34, opacity=0.5, color=C_DISC):
    d = Circle(radius=R, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=opacity)
    d.move_to(P(*center[:2]))
    g = VGroup(d)
    if label:
        g.add(mt(label, size, INK).move_to(d).set_z_index(6))
    return g


def orange_fruit(R, center):
    c = P(*center[:2])
    flesh = Circle(radius=R, stroke_color="#CA8A04", stroke_width=3, fill_color=C_FLESH, fill_opacity=1).move_to(c)
    segs = VGroup(*[Line(c, c + R * 0.92 * np.array([np.cos(a), np.sin(a), 0]), color="#EAB308", stroke_width=2,
                         stroke_opacity=0.7) for a in np.linspace(0, TAU, 10, endpoint=False)])
    peel = Circle(radius=R, stroke_color="#B45309", stroke_width=3).move_to(c)
    peel.set_fill(C_ORG, opacity=1).set_sheen(-0.35, DR)
    rng = np.random.default_rng(7)
    dimples = VGroup()
    for _ in range(38):
        rr, a = R * 0.85 * np.sqrt(rng.random()), rng.random() * TAU
        dimples.add(Dot(c + rr * np.array([np.cos(a), np.sin(a), 0]), radius=0.022, color="#C2410C",
                        fill_opacity=0.7))
    shine = Ellipse(width=0.45 * R, height=0.25 * R, stroke_width=0, fill_color=WHITE, fill_opacity=0.25)
    shine.rotate(PI / 5).move_to(c + UL * 0.45 * R)
    leaf = Ellipse(width=0.55 * R, height=0.2 * R, stroke_width=0, fill_color="#16A34A", fill_opacity=1)
    leaf.rotate(PI / 7).move_to(c + UP * R * 1.02 + RIGHT * 0.28 * R)
    stem = Line(c + UP * R * 0.92, c + UP * R * 1.1, color="#166534", stroke_width=5)
    skin = VGroup(peel, dimples, shine)
    g = VGroup(flesh, segs, skin, stem, leaf)
    g.R, g.c, g.skin = R, c, skin
    return g


def peel_pieces(R, center, n=6):
    c = P(*center[:2])
    return VGroup(*[AnnularSector(inner_radius=0, outer_radius=R, angle=TAU / n, start_angle=k * TAU / n + 0.3,
                                  fill_color=C_ORG, fill_opacity=0.9, stroke_color="#B45309", stroke_width=2)
                    .move_arc_center_to(c) for k in range(n)])


def pill(content, color, fill=C_PANEL, pad=(0.5, 0.3)):
    box = RoundedRectangle(corner_radius=0.14, width=content.width + pad[0], height=content.height + pad[1],
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, content.move_to(box))


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q11"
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
                c.onsets = o[:3] if len(o) >= 3 else [c.dur * fr for fr in (0.02, 0.4, 0.78)]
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

    def header(self, mob, y=None, rt=0.4):
        mob.move_to([L["cx"], y if y is not None else (4.6 if PORTRAIT else 3.2), 0])
        fit(mob, L["max_w"] - 0.3)
        self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        return mob

    def pi_readout(self, tracker, size, color, label="S="):
        """live 'S = 1875π' (whole numbers) bound to a tracker; the digits keep their left edge."""
        lab = mt(label, size, color)
        num = DecimalNumber(tracker.get_value(), num_decimal_places=0, group_with_commas=False, font_size=size,
                            color=color)
        pi = mt(r"\pi", size, color)
        g = VGroup(lab, num, pi).arrange(RIGHT, buff=0.18)
        pi.next_to(num, RIGHT, buff=0.06)

        def upd(m):
            m.set_value(tracker.get_value())
            m.next_to(lab, RIGHT, buff=0.18)
            for s in m.get_family():
                s.set_z_index(20)
        num.add_updater(upd)
        pi.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.06))
        return g.set_z_index(20)

    # ------------------------------------------------------------------ hook: how much leather for this ball?
    def beat_hook(self, c):
        if PORTRAIT:
            ball = leather_ball(1.35, (L["cx"], 2.9))
            qy, ty, ts, tw = 0.85, -0.75, 50, 2.35
        else:
            ball = leather_ball(1.75, (-3.7, 0.05))
            qy, ty, ts, tw = 1.5, -0.45, 64, 2.9
        rad = radius_arrow(ball, r"r=25\,\mathrm{cm}", 40 if PORTRAIT else 42)
        qx = L["cx"] if PORTRAIT else 3.0
        ask = row_of([am("ቆዳ", 48 if PORTRAIT else 56, weight=BOLD, color=C_LEA),
                      mt(r"=\ ?\ \mathrm{cm}^2", 56 if PORTRAIT else 64, INK)], 0.2).move_to(P(qx, qy))
        tiles = VGroup()
        for s in (r"625\pi", r"2500\pi"):
            t = mt(s, ts, INK)
            box = RoundedRectangle(corner_radius=0.16, width=tw, height=1.1 if PORTRAIT else 1.3, stroke_color=DIM,
                                   stroke_width=3, fill_color=C_PANEL, fill_opacity=1)
            tiles.add(VGroup(box, t.move_to(box)))
        qm = lat("?", 64 if PORTRAIT else 76, color=C_ACC, weight=BOLD)
        trow = VGroup(tiles[0], qm, tiles[1]).arrange(RIGHT, buff=0.3).move_to(P(qx, ty))
        fit(trow, L["max_w"] - 0.2)
        self.sfx("whoosh", -12)
        self.play(DrawBorderThenFill(ball[0]), run_time=min(0.8, self.at(c, "ሃያ") - 0.05))
        self.play(FadeIn(ball[1:]), run_time=0.25)
        c.until(self.at(c, "ሃያ"))
        self.sfx("pop", -12)
        self.play(Create(rad[0]), FadeIn(rad[1]), FadeIn(rad[2], shift=UP * 0.15), run_time=0.5)
        c.until(self.at(c, "ምን"))
        self.sfx("pop", -12)
        self.play(FadeIn(ask, shift=DOWN * 0.2), run_time=0.45)
        c.until(self.at(c, "ቆዳ"))
        self.sfx("pop", -10)
        self.play(LaggedStart(FadeIn(tiles[0], shift=UP * 0.2), FadeIn(qm, scale=0.5), FadeIn(tiles[1], shift=UP * 0.2),
                              lag_ratio=0.25), run_time=self.step(c, 0.7))
        self.play(Wiggle(qm, scale_value=1.3), run_time=self.step(c, 0.8))
        self.hook = VGroup(ball, rad, ask, trow)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    def build_question(self, *a, **k):
        card = super().build_question(*a, **k)
        if not PORTRAIT:   # leave room for a two-line subtitle under row D
            card.scale(0.93, about_edge=UP)
        return card

    def build_card(self):
        self.build_question(Q, highlight=("surface area",))

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=min(c.t(0.5), max(0.5, self.at(c, "ስንት") - c.elapsed - 0.1)))
        c.until(self.at(c, "ስንት", 0.1))
        self.beat_highlight_word(c, frac=0.12)

    def beat_opts(self, c, idxs):
        """first option at the start, the second at the cue's sentence break (gap-0.5 onset 1)."""
        for i, t in zip(idxs, (0.0, self.on(c, 1, 0.5, 0.08, gap=0.5))):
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

    # ------------------------------------------------------------------ trap: πr² is one flat circle (YouTube)
    def beat_trap(self, c):
        title = self.header(am("ወጥመዱ", 50, weight=BOLD, color=C_BAD), rt=0.35)
        ball = leather_ball(1.5, (-4.75, 0.1))
        rad = radius_arrow(ball, "r", 38)
        self.play(FadeIn(ball, scale=0.9), run_time=0.45)
        self.play(Create(rad[0]), FadeIn(rad[1:]), run_time=0.3)
        eq = equator_disc(ball)
        disc = flat_disc(1.5, (-0.95, 0.1), opacity=0.5)
        drad = Line(disc.get_center(), disc.get_center() + RIGHT * 1.5, color=C_R, stroke_width=6).set_z_index(5)
        dlab = mt("r", 38, C_R).next_to(drad, UP, buff=0.1)
        area = mt(r"\pi r^2", 44, INK).move_to(disc.get_center() + DOWN * 0.6).set_z_index(6)
        c.until(self.at(c, "ፓይ አር", 0.15))
        self.sfx("whoosh", -12)
        self.play(FadeIn(eq), run_time=0.35)
        self.play(TransformFromCopy(eq, disc[0], path_arc=-0.4), run_time=0.7)
        self.play(Create(drad), FadeIn(dlab), FadeIn(area, scale=0.8), run_time=0.45)
        f1 = ptex([(r"\pi r^2", C_DISC), (r"=\pi\cdot 25^2", INK)], 52)
        f2 = ptex([("=", INK), (r"625\pi", C_BAD)], 60)
        tag = self.badge("A", color=C_BAD, size=30)
        col = VGroup(f1, row_of([f2, tag], 0.3)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(P(3.95, 1.0))
        f2.shift(RIGHT * (f1[1][0].get_left()[0] - f2[0].get_left()[0]))
        tag.next_to(f2, RIGHT, buff=0.3)
        self.play(Write(f1), run_time=0.6)
        c.until(self.at(c, "ስድስት", 0.1))
        self.sfx("pop", -10)
        self.play(FadeIn(f2, shift=UP * 0.2), FadeIn(tag, shift=LEFT * 0.2), run_time=0.5)
        one = am("አንድ ጠፍጣፋ ክብ ብቻ", 30, weight=BOLD, color=C_DISC).next_to(disc, DOWN, buff=0.25)
        self.play(FadeIn(one, shift=UP * 0.15), run_time=0.4)
        c.until(self.at(c, "ግን", 0.1))
        skin = Circle(radius=ball.R + 0.08, color=C_S, stroke_width=9).move_to(ball.c).set_z_index(7)
        skin.rotate(PI / 2)
        whole = am("ሙሉ ቆዳው?", 32, weight=BOLD, color=C_S).next_to(ball, DOWN, buff=0.35)
        q = lat("?", 96, color=C_BAD, weight=BOLD).move_to(P(3.95, -1.25))
        self.sfx("whoosh", -12)
        self.play(Create(skin), FadeIn(whole, shift=UP * 0.15), run_time=self.step(c, 1.0))
        self.sfx("wrong", -14)
        self.play(FadeIn(q, scale=0.5), run_time=self.step(c, 0.35))
        self.play(Wiggle(q, scale_value=1.25), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ surface: leather = the outer skin (YouTube)
    def beat_surface(self, c):
        head = row_of([am("ቆዳው", 46, weight=BOLD, color=C_LEA), mt("=", 52),
                       am("ውጫዊ ገጽ", 46, weight=BOLD, color=C_S)], 0.25)
        self.header(head, rt=0.4)
        ball = leather_ball(1.8, (-3.4, -0.05))
        self.play(FadeIn(ball, scale=0.9), run_time=0.5)
        skin = Circle(radius=ball.R + 0.06, color=C_S, stroke_width=14).move_to(ball.c).set_z_index(7)
        skin.rotate(PI / 2)
        inside = Circle(radius=ball.R - 0.08, stroke_width=0, fill_color=C_VOL, fill_opacity=0.0).move_to(ball.c)
        inside.set_z_index(4)
        sw1 = Circle(radius=0.28, color=C_S, stroke_width=9)
        sw2 = Circle(radius=0.28, stroke_width=0, fill_color=C_VOL, fill_opacity=0.45)
        r1 = row_of([sw1, lat("surface area", 40, color=C_S, weight=BOLD), am("(ቆዳው)", 34, weight=BOLD),
                     check_mark(r=0.24)], 0.3)
        r2 = row_of([sw2, lat("volume", 40, color=C_VOL, weight=BOLD), am("(ውስጡ)", 34, weight=BOLD),
                     x_mark(r=0.24)], 0.3)
        legend = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(P(3.2, -0.05))
        c.until(self.at(c, "የኳሱ", 0.1))
        self.sfx("whoosh", -12)
        self.play(Create(skin), run_time=0.9)
        self.play(FadeIn(r1, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.on(c, 2, 0.5, 0.1))                 # "ይህ ሰርፌስ ኤሪያ ይባላል" (second sentence)
        self.play(inside.animate.set_fill(opacity=0.45), FadeIn(r2, shift=LEFT * 0.2), run_time=0.5)
        r2.set_opacity(0.55)
        c.until(self.at(c, "ሰርፌስ", 0.1))
        self.sfx("ding", -14)
        self.play(skin.animate.scale(1.07), rate_func=there_and_back, run_time=0.6)
        self.play(Circumscribe(r1, color=C_S, buff=0.12), run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ formula: S = 4πr² = 4 great circles (both)
    def beat_formula(self, c):
        s = 60 if PORTRAIT else 66
        head = ptex([("S=", C_S), ("4", C_S), (r"\pi r^2", C_S)], s)
        if PORTRAIT:
            ball = leather_ball(1.15, (L["cx"], 2.75))
            R, gc, gb = 0.72, (L["cx"], -0.4), 0.25
        else:
            ball = leather_ball(1.55, (-4.4, -0.1))
            R, gc, gb = 0.98, (2.9, -0.1), 0.3
        rad = radius_arrow(ball, "r", 36)
        eq = equator_disc(ball)
        eql = mt(r"\pi r^2", 34, INK).next_to(eq, DOWN, buff=0.08).set_z_index(6)
        discs = VGroup(*[flat_disc(R, (0, 0), r"\pi r^2", 34 if PORTRAIT else 38) for _ in range(4)])
        discs.arrange_in_grid(2, 2, buff=gb).move_to(P(*gc))
        nums = VGroup(*[lat(str(k + 1), 26, color=C_DISC, weight=BOLD).next_to(d[0], UL, buff=-0.12)
                        for k, d in enumerate(discs)])
        self.play(FadeIn(ball, scale=0.9), run_time=min(0.6, c.t(0.08)))
        self.play(Create(rad[0]), FadeIn(rad[1:]), FadeIn(eq), run_time=0.45)
        if not PORTRAIT:
            self.play(FadeIn(eql), run_time=0.3)
        four = ptex([("=", C_S), ("4", C_S), (r"\times", C_S), (r"\pi r^2", C_DISC)], s - 8)
        four.next_to(head, RIGHT, buff=0.25)
        grp = VGroup(head, four)
        fit(grp, L["max_w"] - 0.3)
        grp.move_to([L["cx"], 4.6 if PORTRAIT else 3.2, 0])
        c.until(self.at(c, "አራት", 0.15))
        self.sfx("pop", -10)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.5)
        self.play(Circumscribe(head, color=C_S, buff=0.12), run_time=0.7)
        c.until(self.at(c, "ማለትም", 0.1))
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*[TransformFromCopy(eq, d[0], path_arc=-0.5) for d in discs], lag_ratio=0.22),
                  run_time=1.0)
        self.play(*[FadeIn(d[1], scale=0.8) for d in discs], FadeIn(nums), run_time=0.35)
        c.until(self.at(c, "ስፋት", 0.15))
        self.sfx("ding", -12)
        self.play(FadeIn(four, shift=LEFT * 0.2),
                  *[Flash(d[0], color=C_DISC, line_length=0.15, flash_radius=R + 0.1, num_lines=12) for d in discs],
                  run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ orange: the peel fills 4 great circles (YouTube)
    def beat_orange(self, c):
        head = row_of([am("የብርቱካን ልጣጭ", 44, weight=BOLD, color=C_ORG), mt(r"=4\times\pi r^2", 52, C_S)], 0.3)
        self.header(head, y=3.3, rt=0.4)
        R = 1.2
        fruit = orange_fruit(R, (-4.3, -0.15))
        cs = VGroup(*[Circle(radius=R, color=C_DISC, stroke_width=4) for _ in range(4)])
        cs.arrange_in_grid(2, 2, buff=0.3).move_to(P(2.6, 0.2))
        eq = DashedVMobject(Circle(radius=R, color=C_DISC, stroke_width=4), num_dashes=30).move_to(fruit.c)
        eq.set_z_index(8)
        self.play(FadeIn(fruit, scale=0.9), run_time=0.5)
        self.play(Create(eq), run_time=0.5)
        self.play(LaggedStart(*[TransformFromCopy(eq, ci) for ci in cs], lag_ratio=0.15), run_time=0.9)
        starts = [self.on(c, k, fr, 0.15) for k, fr in ((1, 0.37), (2, 0.49), (3, 0.59), (4, 0.68))]
        fills = VGroup()
        for k, (ci, t) in enumerate(zip(cs, starts)):
            c.until(t)
            tgt = peel_pieces(R * 0.97, ci.get_center())
            srcs = VGroup(*[p.copy().scale(0.3).move_to(fruit.c + 0.5 * R * np.array(
                [np.cos(j * 1.1 + k), np.sin(j * 1.1 + k), 0])) for j, p in enumerate(tgt)])
            self.sfx("pop", -16)
            self.play(LaggedStart(*[Transform(sp, tp, path_arc=-0.6) for sp, tp in zip(srcs, tgt)], lag_ratio=0.08),
                      fruit.skin.animate.set_opacity(0.75 * (1 - (k + 1) / 4)),
                      run_time=0.55)
            fills.add(srcs)
        self.sfx("ding", -12)
        self.play(*[Flash(ci, color=C_ORG, line_length=0.16, flash_radius=R + 0.1, num_lines=12) for ci in cs],
                  run_time=self.step(c, 0.6))
        self.play(Circumscribe(head[1], color=C_S, buff=0.1), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ calc: r² = 625, ×4π → 2500π (both)
    def beat_calc(self, c):
        s = 46 if PORTRAIT else 54
        l1 = ptex([("r=25", C_R), (r"\ \Rightarrow\ ", DIM), ("r^2", C_R), ("=25^2", INK), ("=625", C_R)], s)
        l2 = ptex([("S=", C_S), (r"4\pi r^2", C_S), (r"=4\pi\times", INK), ("625", C_R)], s)
        l3 = ptex([("=", INK), (r"2500\pi\ \mathrm{cm}^2", C_S)], s + 4)
        if PORTRAIT:
            R, gb = 0.72, 0.22
            eqs = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            fit(eqs, L["max_w"] - 0.2)
            eqs.move_to(P(L["cx"], 3.85))
            gcen, rop = P(L["cx"], 0.15), P(L["cx"], -1.95)
        else:
            R, gb = 0.9, 0.26
            eqs = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(P(-3.0, 0.55))
            gcen, rop = P(3.75, 0.55), P(3.75, -1.95)
        l3.align_to(l2[2], LEFT)
        l3[1].shift(RIGHT * 0.15)
        discs = VGroup(*[flat_disc(R, (0, 0), r"\pi r^2", 34) for _ in range(4)]).arrange_in_grid(2, 2, buff=gb)
        discs.move_to(gcen)
        S = ValueTracker(0)
        ro = self.pi_readout(S, s, C_S).move_to(rop)
        self.play(FadeIn(discs, scale=0.9), FadeIn(l1[0], shift=UP * 0.15), run_time=min(0.6, c.t(0.06)))
        self.play(FadeIn(l1[1:4], shift=UP * 0.15), run_time=0.5)
        c.until(self.at(c, "ስድስት", 0.1))
        new_l = [mt(r"625\pi", 34 if PORTRAIT else 38, INK).move_to(d[1]).set_z_index(6) for d in discs]
        self.sfx("pop", -12)
        self.play(FadeIn(l1[4], shift=LEFT * 0.15), run_time=0.4)
        self.play(*[ReplacementTransform(d[1], nl) for d, nl in zip(discs, new_l)], run_time=0.5)
        for d, nl in zip(discs, new_l):
            d.remove(d[1])
            d.add(nl)
        c.until(self.at(c, "በአራት", 0.12))
        self.play(FadeIn(l2[:3], shift=UP * 0.15), FadeIn(ro), run_time=0.45)
        self.play(TransformFromCopy(l1[4][1:], l2[3]), run_time=0.4)
        t_end = self.at(c, "ሁለት ሺህ", 0.15)
        per = max(0.3, min(0.55, (t_end - c.elapsed) / 4))
        for k, d in enumerate(discs):
            self.sfx("tick", -12)
            self.play(d[0].animate.set_fill(C_S, opacity=0.55).set_stroke(C_S), S.animate(rate_func=lambda t: float(t >= 0.5)).set_value(625 * (k + 1)),
                      run_time=per)
        c.until(t_end)
        bx = SurroundingRectangle(l3[1], color=C_S, buff=0.12, corner_radius=0.1, stroke_width=5)
        self.sfx("ding", -10)
        self.play(FadeIn(l3, shift=UP * 0.15), run_time=0.45)
        self.play(Create(bx), Flash(l3[1], color=C_S, line_length=0.22, flash_radius=0.9, num_lines=14),
                  run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ approx: ≈ 7854 cm², drawn to scale (YouTube)
    def beat_approx(self, c):
        head = ptex([(r"2500\pi", C_S), (r"\approx 2500\times 3.1416", INK)], 56)
        self.header(head, rt=0.4)
        k = 0.05                                          # 1 cm → 0.05 units (50 cm ball = 2.5)
        side = np.sqrt(2500 * np.pi) * k                  # ≈ 88.6 cm
        ball = leather_ball(25 * k, (-4.3, -0.5))
        dim_b = DoubleArrow(ball.c + LEFT * ball.R + DOWN * (ball.R + 0.35), ball.c + RIGHT * ball.R + DOWN * (ball.R + 0.35),
                            buff=0, color=DIM, stroke_width=3, tip_length=0.15)
        dl_b = mt(r"50\ \mathrm{cm}", 38, INK).next_to(dim_b, DOWN, buff=0.1)
        sq = Square(side_length=side, stroke_color=C_LEA2, stroke_width=4).move_to(P(1.2, -0.3))
        sq.set_fill(C_LEA, opacity=0.9).set_sheen(-0.3, DR)
        stitch = DashedVMobject(Square(side_length=side - 0.18, color=C_STITCH, stroke_width=2).move_to(sq),
                                num_dashes=60, dashed_ratio=0.5)
        dim_s = DoubleArrow(sq.get_corner(UR) + RIGHT * 0.3, sq.get_corner(DR) + RIGHT * 0.3, buff=0, color=DIM,
                            stroke_width=3, tip_length=0.15)
        dl_s = mt(r"\approx 88.6\ \mathrm{cm}", 38, INK).next_to(dim_s, RIGHT, buff=0.12)
        A = ValueTracker(0)
        num = DecimalNumber(0, num_decimal_places=0, group_with_commas=False, font_size=58, color=WHITE)
        unit = mt(r"\mathrm{cm}^2", 50, WHITE)
        apx = mt(r"\approx", 58, WHITE)
        val = VGroup(apx, num, unit).arrange(RIGHT, buff=0.15).move_to(sq).set_z_index(20)

        def upd(m):
            m.set_value(A.get_value())
            m.next_to(apx, RIGHT, buff=0.15)
            for s_ in m.get_family():
                s_.set_z_index(20)
        num.add_updater(upd)
        unit.add_updater(lambda m: m.next_to(num, RIGHT, buff=0.12).align_to(num, DOWN))
        m2 = mt(r"\approx 0.785\ \mathrm{m}^2", 42, C_LEA).next_to(dl_s, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(FadeIn(ball, scale=0.9), GrowArrow(dim_b), FadeIn(dl_b), run_time=0.5)
        c.until(self.at(c, "ሰባት", 0.1))
        self.sfx("whoosh", -12)
        t_end = self.on(c, 1, 0.58, 0.1, gap=0.5)       # "… ስኩዌር ሴንቲሜትር ቆዳ ነው"
        rt = max(1.0, min(2.6, t_end - c.elapsed))
        self.add(val)
        self.play(GrowFromPoint(sq, sq.get_corner(DL)), A.animate.set_value(2500 * np.pi), run_time=rt, rate_func=smooth)
        self.play(Create(stitch), GrowArrow(dim_s), FadeIn(dl_s), run_time=0.45)
        c.until(t_end)
        self.sfx("ding", -12)
        self.play(FadeIn(m2, shift=UP * 0.15), Flash(val, color=C_LEA, line_length=0.22, flash_radius=1.6, num_lines=14),
                  run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail (YouTube)
    def beat_why(self, c):
        o = self.opts
        sz = 24
        m = sz + 10
        chips = {
            "A": [mt(r"\pi r^2", m, C_DISC), am("= አንድ ክብ ብቻ", sz, weight=BOLD)],
            "C": [mt(r"4\pi r=100\pi", m, C_BAD), am("· r ስኩዌር አልተደረገም", sz, weight=BOLD)],
            "D": [am("π የለውም", sz, weight=BOLD), lat("·", sz, color=DIM), mt(r"1250\pi=2\pi r^2", m, C_BAD),
                  am("= የግማሽ ኳስ ገጽ", sz, weight=BOLD)],
        }
        for n, L_ in enumerate(("A", "C", "D")):
            i = "ABCD".index(L_)
            c.until(self.at(c, WHY_MARKS[n], 0.05))
            chip = self.row_chip(i, chips[L_], C_BAD, cover=0.6 if PORTRAIT else 0.0)
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(0.75), FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        self.play(Circumscribe(o[self.answer_k][0], color=C_ACC, buff=0.06), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ tip cards
    def beat_tip(self, c):
        sz = 36
        r1 = row_of([am("ቆዳ · ቀለም · ልጣጭ", sz, weight=BOLD), mt(r"\Rightarrow", 46),
                     lat("surface area", sz, color=C_S, weight=BOLD), mt(r"4\pi r^2", 52, C_S)], 0.28)
        r2 = row_of([am("ይዘት (ምን ያህል ይይዛል)", sz, weight=BOLD), mt(r"\Rightarrow", 46),
                     lat("volume", sz, color=C_VOL, weight=BOLD), mt(r"\frac{4}{3}\pi r^3", 52, C_VOL)], 0.28)
        g = self.card("የፈተና ምክር", [r1, r2])
        box, content = g
        for r in (r1, r2):
            r.align_to(content, LEFT)
            r.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for r, t in zip((r1, r2), (self.at(c, "ቆዳ", 0.15), self.at(c, "ይዘት", 0.15))):
            c.until(t)
            self.sfx("pop", -12)
            self.play(r.animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(r1, color=C_S, buff=0.08), run_time=self.step(c, 0.9))
        self.tail(c)

    def beat_tt_tip(self, c):
        r1 = row_of([am("የኳስ ገጽ", 40, weight=BOLD), mt(r"S=4\pi r^2", 60, C_S)], 0.35)
        mini = VGroup(*[flat_disc(0.42, (0, 0), r"\pi r^2", 24) for _ in range(4)]).arrange(RIGHT, buff=0.15)
        r2 = row_of([mt("=4\\times", 48, C_S), mini], 0.2)
        g = self.card("አስታውሱ", [r1, r2])
        box, content = g
        r1.set_opacity(0)
        r2.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "የኳስ", 0.15))
        self.sfx("pop", -12)
        self.play(r1.animate.set_opacity(1), run_time=0.4)
        c.until(self.at(c, "አራት", 0.15))
        self.sfx("pop", -12)
        self.play(r2.animate.set_opacity(1), run_time=0.4)
        for d in mini:
            d[0].set_fill(opacity=0.5)
        self.play(Circumscribe(r1[1], color=C_S, buff=0.1), run_time=self.step(c, 0.9))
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
        with self.cue("surface") as c:
            self.clear(c.t(0.04))
            self.beat_surface(c)
        with self.cue("formula") as c:
            self.clear(c.t(0.04))
            self.beat_formula(c)
        with self.cue("orange") as c:
            self.clear(c.t(0.04))
            self.beat_orange(c)
        with self.cue("calc") as c:
            self.clear(c.t(0.04))
            self.beat_calc(c)
        with self.cue("approx") as c:
            self.clear(c.t(0.04))
            self.beat_approx(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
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
            self.beat_next(c, 12, "investment · linear programming")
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
        with self.cue("formula") as c:
            self.clear(c.t(0.04))
            self.beat_formula(c)
        with self.cue("calc") as c:
            self.clear(c.t(0.04))
            self.beat_calc(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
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
