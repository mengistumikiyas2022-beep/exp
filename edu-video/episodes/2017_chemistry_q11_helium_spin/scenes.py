"""2017 E.C. Chemistry · Question 11 — the quantum numbers of helium's two electrons: same orbital (1s), opposite
spin (answer B).

Helium has Z = 2 → 1s². Both electrons sit in the one 1s orbital, so n = 1, l = 0 and m_l = 0 are the same for both
(l = 0 allows only m_l = 0). The Pauli exclusion principle forbids two electrons of one atom from sharing all four
quantum numbers, so m_s must differ: (1, 0, 0, +½) and (1, 0, 0, −½) — ↑↓ in one box.
A: both m_l are 0 (the same) · C: same orbital and same spin = all four the same (Pauli ✗) · D (the trap): "same
orbital, so everything is the same" — Pauli ✗.

What the animation shows:
    * hook: a He atom and its 1s box holding the first electron ↑; two neutral plates "↑↑ same spin?" and
      "↑↓ opposite spin?", both with a yellow second arrow and a "?" (neither is marked).
    * trap: option D is boxed; a chip agrees "one orbital ✓", then turns into "n, l, m_l the same — m_s = ?".
    * config: nucleus 2+, the 1s shell, two electrons pop in (live 1s^N count 0 → 2) and drop into one 1s box.
    * shared: a two-row quantum-number panel (e₁, e₂ × n, l, m_l, m_s); the "1" of 1s flies into both n slots, the
      "s" into both l slots, "l = 0 → m_l = 0" into both m_l slots; "=" links the three shared columns.
    * pauli: the Pauli rule banner; e₁ gets ↑ (+½); e₂ tries ↑ (+½) too — all four columns light up "=" in red and
      the second ↑ bounces off the box with a ✗ (this kills C and D).
    * spin: e₂'s arrow flips to ↓, m_s = −½ fills, ↓ drops in beside ↑; "≠" on the m_s column.
    * box: a third electron tries the full box: +½ taken, −½ taken → bounced (✗); "one orbital → at most 2 e⁻ (↑↓)".
    * answer B; why A, C, D fail (each option's own quantum numbers on a chip) and B's two sets; tip; recap;
      next: Question 12.
Colour code: n / shell → blue · l → orange · m_l → teal · m_s / spin → pink · nucleus → red · Pauli → violet.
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

C_N = "#60A5FA"      # n / shell
C_L = "#FB923C"      # l
C_ML = "#2DD4BF"     # m_l
C_MS = "#F472B6"     # m_s / spin arrows
C_NUC = "#F87171"    # nucleus
C_PAULI = "#A78BFA"  # Pauli exclusion principle
C_E = "#E5E7EB"      # an electron whose spin is not chosen yet

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["He 1s² · ሁለቱም 1s ውስጥ",
         "ስፒናቸው ተቃራኒ (+½ · −½)",
         "መልሱ B"]
WHY_MARKS = ("ሁለቱም", "ተመሳሳይ", "አራቱም")

_vs.SUB_COLOURS += [(r"m_l", C_ML), (r"m_s|spin", C_MS), (r"Pauli", C_PAULI)]

COLS = (("n", "n", C_N), ("l", "l", C_L), ("ml", "m_l", C_ML), ("ms", "m_s", C_MS))


def mt(s, size=40, color=INK):
    return MathTex(s, font_size=size, color=color)


def fs(x):
    return round(x * (0.85 if PORTRAIT else 1.0))


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def unit(deg):
    a = deg * DEGREES
    return np.array([np.cos(a), np.sin(a), 0.0])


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


def electron(r=0.11, color=C_E):
    return VGroup(Dot(radius=r * 1.9, color=color, fill_opacity=0.25), Dot(radius=r, color=color))


def spin_arrow(box, up=True, color=C_MS, dx=None):
    """↑ in the left half / ↓ in the right half of an orbital box."""
    s = box.width
    dx = (-0.2 if up else 0.2) * s if dx is None else dx * s
    a, b = box.get_bottom() + UP * s * 0.14, box.get_top() + DOWN * s * 0.14
    if not up:
        a, b = b, a
    return Arrow(a + RIGHT * dx, b + RIGHT * dx, buff=0, color=color, stroke_width=8,
                 max_tip_length_to_length_ratio=0.28).set_z_index(8)


def qset(pre, sign, size):
    """'(1, 0, 0, ±½)' with the m_s part in pink; pre: e.g. 'e_1:\\ '."""
    m = MathTex(pre + r"(1,\,0,\,0,\,", sign + r"\tfrac{1}{2}", ")", font_size=size, color=INK)
    m[1].set_color(C_MS)
    return m


def pill(content, color, fill=BG, pad=(0.36, 0.24)):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + pad[0], height=content.height + pad[1],
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box))


def row_of(parts, buff=0.18):
    return VGroup(*parts).arrange(RIGHT, buff=buff)


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Chemistry · Q11"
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
                c.onsets = o[:3] if len(o) >= 3 else [c.dur * f for f in (0.02, 0.4, 0.75)]
            elif cid == "why":                    # one chip per spoken phrase (A, C, D)
                c.onsets = [self.at(c, m, 0.0) for m in WHY_MARKS]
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

    # ------------------------------------------------------------------ geometry
    def geom(self):
        if PORTRAIT:
            cx = L["cx"]
            return dict(atom=P(cx - 1.3, 3.5), r=0.95, nuc=0.28, box=P(cx + 1.55, 3.4), side=1.0,
                        cols=[cx - 1.5 + 1.25 * k for k in range(4)], rl=cx - 2.75, yh=1.85, y1=1.0, y2=-0.2,
                        sw=1.08, sh=0.82, vs=40, ls=34, status=P(cx, -1.55), st_w=6.3)
        return dict(atom=P(-5.0, 0.95), r=1.15, nuc=0.32, box=P(-5.0, -1.75), side=0.92,
                    cols=[0.35 + 1.75 * k for k in range(4)], rl=-1.2, yh=2.6, y1=1.7, y2=0.2,
                    sw=1.45, sh=0.95, vs=50, ls=42, status=P(2.95, -1.55), st_w=7.4)

    # ------------------------------------------------------------------ the He atom + its 1s box
    def build_stage(self):
        g = self.G = self.geom()
        A, r = g["atom"], g["r"]
        nuc = VGroup(Circle(radius=g["nuc"], fill_color=C_NUC, fill_opacity=1, stroke_color=WHITE, stroke_width=2),
                     mt("2+", fs(28), WHITE)).move_to(A).set_z_index(6)
        shell = Circle(radius=r, color=C_N, stroke_width=3, stroke_opacity=0.7).move_to(A)
        he = VGroup(lat("He", fs(50), weight=BOLD, color=INK), mt("Z=2", fs(32), DIM))
        if PORTRAIT:
            he.arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to(A + UP * (r + 0.42))
        else:
            he.arrange(DOWN, buff=0.1).move_to(A + UL * 1.2 + RIGHT * 0.1 + UP * 0.2)
        box = Square(side_length=g["side"], stroke_color=INK, stroke_width=4, fill_color=C_CARD,
                     fill_opacity=1).move_to(g["box"])
        lab = VGroup(lat("1", fs(44), weight=BOLD, color=C_N), lat("s", fs(44), weight=BOLD, color=C_L)
                     ).arrange(RIGHT, buff=0.03, aligned_edge=DOWN)
        lab.next_to(box, LEFT, buff=0.3)
        self.K = ValueTracker(0)
        cnt = self.readout("", self.K, "", decimals=0, color=INK, size=fs(30))
        cnt.move_to(lab.get_corner(UR) + RIGHT * 0.14 + UP * 0.02)
        cap = am("orbital", fs(24), color=DIM).next_to(box, DOWN, buff=0.12)
        self.e_dots = [electron().move_to(A + r * unit(a)).set_z_index(7) for a in (35, 215)]
        self.st = dict(nuc=nuc, shell=shell, he=he, box=box, lab=lab, cnt=cnt, cap=cap)
        self.in_box = [None, None]     # what sits in the 1s box for e1 / e2
        return self.st

    def stage_in(self, rt, electrons=0):
        s = self.build_stage()
        parts = [s["shell"], s["nuc"], s["he"], s["box"], s["lab"], s["cap"]]
        anims = [FadeIn(m) for m in parts]
        if electrons:
            self.K.set_value(electrons)
            for k in range(electrons):
                d = electron(0.09).move_to(self.box_spot(k)).set_z_index(8)
                self.in_box[k] = d
                anims += [FadeIn(self.e_dots[k]), FadeIn(d)]
        self.play(*anims, run_time=rt)
        self.add(s["cnt"])

    def box_spot(self, k):
        b = self.st["box"]
        return b.get_center() + RIGHT * (-0.2 if k == 0 else 0.2) * b.width

    # ------------------------------------------------------------------ the quantum-number panel (2 rows x 4)
    def build_panel(self):
        g = self.G
        self.slot, self.pv = {}, {}
        slots, heads, rows = VGroup(), VGroup(), VGroup()
        for k, (key, tex, col) in enumerate(COLS):
            x = g["cols"][k]
            heads.add(mt(tex, g["ls"], col).move_to(P(x, g["yh"])))
            for ri, y in ((0, g["y1"]), (1, g["y2"])):
                b = RoundedRectangle(corner_radius=0.14, width=g["sw"], height=g["sh"], stroke_color=col,
                                     stroke_width=4, fill_color=C_CARD, fill_opacity=1).move_to(P(x, y))
                self.slot[(ri, key)] = b
                self.pv[(ri, key)] = mt("?", g["vs"], DIM).move_to(b).set_z_index(5)
                slots.add(b)
        for ri, y in ((0, g["y1"]), (1, g["y2"])):
            rows.add(VGroup(electron(0.08), mt(f"e_{ri + 1}", g["ls"] - 4, INK)).arrange(RIGHT, buff=0.12)
                     .move_to(P(g["rl"], y)))
        self.panel = VGroup(heads, slots, rows)
        self.links = {}
        return self.panel

    def panel_in(self, rt):
        p = self.build_panel()
        self.play(FadeIn(p, shift=DOWN * 0.15), *[FadeIn(v) for v in self.pv.values()], run_time=rt)

    def val(self, ri, key, tex, color):
        return mt(tex, self.G["vs"], color).move_to(self.slot[(ri, key)]).set_z_index(5)

    def fill(self, key, tex, color, rows=(0, 1), src=None, rt=0.6, flash=True):
        anims, news = [], []
        for ri in rows:
            new = self.val(ri, key, tex, color)
            old = self.pv[(ri, key)]
            if src is not None:
                fly = src.copy().set_z_index(9)
                anims += [ReplacementTransform(fly, new), FadeOut(old, scale=0.5)]
            else:
                anims.append(ReplacementTransform(old, new))
            self.pv[(ri, key)] = new
            news.append(new)
        self.play(*anims, run_time=rt)
        if flash:
            self.play(*[Flash(self.slot[(ri, key)], color=color, line_length=0.16, num_lines=10, flash_radius=0.5)
                        for ri in rows], run_time=0.3)

    def link(self, key, sym="=", color=C_ACC):
        """'=' (or '≠') between the e1 and e2 slots of a column."""
        a, b = self.slot[(0, key)], self.slot[(1, key)]
        m = mt(sym, fs(40), color).move_to((a.get_bottom() + b.get_top()) / 2).set_z_index(9)
        m.set_stroke(BG, 5, background=True)
        return m

    def swap_status(self, new, rt=0.4):
        old = getattr(self, "status", None)
        fit(new, self.G["st_w"])
        new.move_to(self.G["status"])
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.15), FadeIn(new, shift=UP * 0.15), run_time=rt)
            self.remove(old)
        else:
            self.play(FadeIn(new, shift=UP * 0.15), run_time=rt)
        self.status = new

    # ------------------------------------------------------------------ hook: same spin or opposite?
    def hook_plate(self, w, h, second_up, text):
        pl = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=DIM, stroke_width=3,
                              fill_color=C_PANEL, fill_opacity=1)
        side = min(w, h) * 0.42
        b = Square(side_length=side, stroke_color=INK, stroke_width=4, fill_color=C_CARD, fill_opacity=1)
        b.move_to(pl.get_center() + UP * h * 0.08)
        a1 = spin_arrow(b, True, C_MS)
        a2 = spin_arrow(b, second_up, C_ACC, dx=0.2)
        lab = am(text, fs(28), color=INK, weight=BOLD).next_to(b, DOWN, buff=0.22)
        fit(lab, w - 0.3)
        qm = lat("?", fs(60), weight=BOLD, color=C_ACC).next_to(b, RIGHT, buff=0.2).shift(UP * 0.25)
        g = VGroup(pl, b, a1, a2, lab, qm)
        g.parts = dict(pl=pl, b=b, a1=a1, a2=a2, lab=lab, qm=qm)
        return g

    def beat_hook(self, c):
        s = self.build_stage()
        g = self.G
        title = row_of([lat("He", fs(52), weight=BOLD, color=INK), am("ሁለተኛው electron", fs(44), color=INK,
                                                                       weight=BOLD)], buff=0.3)
        if PORTRAIT:
            title.move_to(P(L["cx"], 4.9))
            s["shell"].move_to(P(L["cx"] - 1.55, 2.95))
            s["nuc"].move_to(s["shell"])
            s["box"].move_to(P(L["cx"] + 1.65, 2.95))
            A, B = self.hook_plate(2.9, 2.75, True, "ተመሳሳይ spin?"), self.hook_plate(2.9, 2.75, False, "ተቃራኒ spin?")
            A.move_to(P(L["cx"] - 1.6, -0.55))
            B.move_to(P(L["cx"] + 1.6, -0.55))
            vs = am("ወይስ", 30, color=C_ACC, weight=BOLD).move_to(P(L["cx"], 1.15))
        else:
            title.move_to(P(0, 3.0))
            s["shell"].move_to(P(-4.7, 0.35))
            s["nuc"].move_to(s["shell"])
            s["box"].move_to(P(-4.7, -1.9)).scale(0.9)
            A, B = self.hook_plate(3.2, 3.5, True, "ተመሳሳይ spin?"), self.hook_plate(3.2, 3.5, False, "ተቃራኒ spin?")
            A.move_to(P(-0.35, -0.15))
            B.move_to(P(5.05, -0.15))
            vs = am("ወይስ", 40, color=C_ACC, weight=BOLD).move_to(P(2.35, -0.15))
        s["lab"].next_to(s["box"], LEFT, buff=0.25)
        A0, r = s["shell"].get_center(), s["shell"].width / 2
        e1, e2 = (electron().move_to(A0 + r * unit(a)).set_z_index(7) for a in (35, 215))
        up = spin_arrow(s["box"], True, C_MS)
        q2 = lat("?", fs(48), weight=BOLD, color=C_ACC).next_to(e2, DOWN, buff=0.08).set_z_index(8)
        a, b = A.parts, B.parts
        self.sfx("whoosh", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), GrowFromCenter(s["nuc"]), Create(s["shell"]),
                  run_time=min(0.9, c.t(0.09)))
        self.play(FadeIn(e1, scale=0.4), FadeIn(s["box"]), FadeIn(s["lab"]), GrowArrow(up), run_time=0.5)
        c.until(self.on(c, 1, 0.22))
        self.sfx("pop", -12)
        self.play(FadeIn(e2, scale=0.4), FadeIn(q2, shift=DOWN * 0.15), run_time=0.4)
        self.play(Wiggle(q2), run_time=0.6)
        c.until(self.on(c, 4, 0.55))
        self.sfx("pop", -12)
        self.play(FadeIn(a["pl"]), FadeIn(a["b"]), FadeIn(a["a1"]), FadeIn(a["lab"], shift=DOWN * 0.1), run_time=0.35)
        self.play(GrowArrow(a["a2"]), FadeIn(a["qm"], scale=0.5), run_time=0.35)
        c.until(self.on(c, 6, 0.73))
        self.sfx("pop", -12)
        self.play(FadeIn(vs, scale=1.3), FadeIn(b["pl"]), FadeIn(b["b"]), FadeIn(b["a1"]),
                  FadeIn(b["lab"], shift=DOWN * 0.1), run_time=0.35)
        self.play(GrowArrow(b["a2"]), FadeIn(b["qm"], scale=0.5), run_time=0.35)
        self.play(Wiggle(a["qm"]), Wiggle(b["qm"]), run_time=self.step(c, 0.9))
        self.hook = VGroup(title, s["nuc"], s["shell"], s["box"], s["lab"], e1, e2, up, q2, A, B, vs)
        self.tail(c)

    # ------------------------------------------------------------------ question + options
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.35))
        c.until(self.at(c, "ትክክለኛው", 0.2))
        if len(self.q_hl):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_hl, color=C_BAD, buff=0.06), run_time=self.step(c, 0.9))
        self.tail(c)

    def beat_opts(self, c, idxs):
        """first option at the start, the second at the cue's sentence break (gap-0.5 onset 2)."""
        for i, t in zip(idxs, (0.0, self.on(c, 2, 0.5, 0.08, gap=0.5))):
            c.until(t)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.tail(c)

    def build_question(self, *a, **k):
        card = super().build_question(*a, **k)
        if not PORTRAIT:   # long stem + 4 two-line rows: leave room for a two-line subtitle under row D
            card.scale(0.93, about_edge=UP)
        return card

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def mini_box(self, n_dots=2, s=0.42):
        b = Square(side_length=s, stroke_color=INK, stroke_width=3)
        ds = VGroup(*[Dot(b.get_center() + RIGHT * (-0.2 if k == 0 else 0.2) * s, radius=0.05, color=C_E)
                      for k in range(n_dots)])
        return VGroup(b, ds)

    def beat_trap(self, c):
        o = self.opts
        sz = 22 if PORTRAIT else 24
        self.play(*[o[j].animate.set_opacity(0.35) for j in (0, 1, 2)], o[3][0].animate.set_stroke(C_ACC, width=5),
                  run_time=c.t(0.06))
        c.until(self.on(c, 2, 0.3))          # "ሁለቱም ኤሌክትሮኖች፣ አንድ ኦርቢታል ውስጥ ናቸው"
        chip1 = self.row_chip(3, [self.mini_box(), am("አንድ orbital", sz, color=INK, weight=BOLD),
                                  check_mark(r=0.13)], color=C_ACC, cover=0.0 if not PORTRAIT else 0.6)
        self.sfx("pop", -12)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.on(c, 5, 0.7))          # "ታዲያ አራቱም ቁጥሮች አንድ ናቸው?"
        chip2 = self.row_chip(3, [mt(r"n,\,l,\,m_l", sz + 8, C_ACC), am("አንድ", sz, color=INK, weight=BOLD),
                                  lat("·", sz, color=DIM), mt(r"m_s=\,?", sz + 8, C_BAD)], color=C_ACC, cover=0.0 if not PORTRAIT else 0.6)
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip1, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        c.until(self.on(c, 6, 0.8))
        self.play(Wiggle(chip2[1][3]), run_time=self.step(c, 0.9))
        self.trap_chip = chip2
        self.tail(c)

    # ------------------------------------------------------------------ config: He, Z = 2, 1s²
    def beat_config(self, c):
        s = self.build_stage()
        self.play(GrowFromCenter(s["nuc"]), Create(s["shell"]), FadeIn(s["he"], shift=RIGHT * 0.2),
                  run_time=c.t(0.08))
        self.play(FadeIn(s["box"]), FadeIn(s["lab"]), FadeIn(s["cap"]), run_time=0.3)
        self.add(s["cnt"])
        for k, (ti, fr) in enumerate(((1, 0.11), (2, 0.17))):
            c.until(self.on(c, ti, fr))
            self.sfx("pop", -12)
            self.frozen(s["cnt"], FadeIn(self.e_dots[k], scale=0.3), self.K.animate.set_value(k + 1), run_time=0.35)
        c.until(self.on(c, 3, 0.4))          # "ሁለቱም፣ አንድ ኤስ ኦርቢታል ውስጥ ይገባሉ"
        drops = []
        for k in range(2):
            d = electron(0.09).move_to(self.box_spot(k)).set_z_index(8)
            self.in_box[k] = d
            drops.append(ReplacementTransform(self.e_dots[k].copy(), d))
        self.sfx("whoosh", -12)
        self.play(*drops, self.e_dots[0].animate.set_opacity(0.35), self.e_dots[1].animate.set_opacity(0.35),
                  run_time=0.8, path_arc=-0.6)
        c.until(self.on(c, 4, 0.5))
        self.play(Circumscribe(VGroup(s["box"], s["lab"], s["cnt"]), color=C_ACC, buff=0.12), run_time=0.7)
        c.until(self.on(c, 5, 0.65))
        tag = row_of([lat("He", fs(40), weight=BOLD), mt(r"\Rightarrow", fs(44)), mt(r"1s^2", fs(52), C_ACC)])
        self.sfx("ding", -12)
        if PORTRAIT:
            tag.move_to(P(L["cx"], 1.2))
        else:
            tag.move_to(P(2.2, 0.6)).scale(1.4)
        self.play(FadeIn(tag, scale=0.8), run_time=0.4)
        self.cfg_tag = tag
        self.tail(c)

    # ------------------------------------------------------------------ shared: n, l, m_l the same
    def beat_shared(self, c, tt=False):
        lab_rt, fill_rt = (0.0, 0.4) if tt else (0.3, 0.5)
        if tt:      # "ሁለቱም አንድ ኤስ ውስጥ ናቸው። ሶስቱ ቁጥሮች አንድ ናቸው።" — atom, box and panel come in together
            self.clear(c.t(0.04))
            self.stage_in(c.t(0.08), electrons=2)
            for d in self.e_dots:
                d.set_opacity(0.35)
            self.panel_in(c.t(0.06))
            t_n = t_l = t_ml = 0.0
            t_eq = self.on(c, 1, 0.55, 0.15)
        else:       # "አንድ ኤስ ማለት፣ ኤን አንድ፣ ኤል ዜሮ፣ ኤም ኤል ዜሮ ነው። ይህ ለሁለቱም አንድ ነው።"
            self.drop(self.cfg_tag, rt=c.t(0.03))
            self.panel_in(c.t(0.06))
            t_n, t_l, t_ml = self.on(c, 1, 0.2, 0.5), self.on(c, 2, 0.28, 0.1), self.on(c, 3, 0.4, -0.25)
            t_eq = self.on(c, 4, 0.7, 0.2)
        lab = self.st["lab"]
        for key, tex, col, src, t in (("n", "1", C_N, lab[0], t_n), ("l", "0", C_L, lab[1], t_l)):
            c.until(t)
            if lab_rt:
                self.play(Indicate(src, color=col, scale_factor=1), run_time=lab_rt)
            self.fill(key, tex, col, src=src, rt=fill_rt, flash=not tt)
        c.until(t_ml)
        rule = row_of([mt(r"l=0", fs(44), C_L), mt(r"\Rightarrow", fs(44)), mt(r"m_l=0", fs(44), C_ML),
                       am("ብቻ", fs(30), color=INK, weight=BOLD)], buff=0.22)
        self.swap_status(pill(rule, C_ML), rt=0.35)
        self.fill("ml", "0", C_ML, src=self.status[1][2], rt=fill_rt, flash=not tt)
        c.until(t_eq)
        eqs = [self.link(k) for k in ("n", "l", "ml")]
        self.sfx("ding", -12)
        self.play(LaggedStart(*[FadeIn(e, scale=1.6) for e in eqs], lag_ratio=0.25), run_time=0.6)
        cols = VGroup(*[self.slot[(ri, k)] for ri in (0, 1) for k in ("n", "l", "ml")])
        self.play(Circumscribe(cols, color=C_ACC, buff=0.1), run_time=self.step(c, 0.9))
        self.eqs = eqs
        self.tail(c)

    # ------------------------------------------------------------------ Pauli: all four the same? no.
    def beat_pauli(self, c, tt=False):
        """tt: the short TikTok line 'Pauli, though, does not allow all four to be the same'."""
        sz = fs(30)
        head = VGroup(lat("Pauli exclusion principle", fs(32), weight=BOLD, color=C_PAULI),
                      am("ሁለት electrons አራቱንም ቁጥሮች መጋራት አይችሉም", sz, color=INK, weight=BOLD)
                      ).arrange(DOWN, buff=0.14)
        self.sfx("pop", -10)
        self.swap_status(pill(head, C_PAULI, pad=(0.5, 0.3)), rt=self.step(c, 0.45))
        if tt:
            t1, t2, t3, t4 = 0.0, self.on(c, 1, 0.22), self.on(c, 2, 0.38), self.on(c, 4, 0.56, 0.05)
        else:
            t1, t2, t3, t4 = self.on(c, 2, 0.3), self.on(c, 3, 0.45), self.on(c, 5, 0.62), self.on(c, 8, 0.86)
        b = self.st["box"]
        # e1: ↑ (+½)
        c.until(t1)
        up1 = spin_arrow(b, True, C_MS)
        self.sfx("whoosh", -14)
        self.play(ReplacementTransform(self.in_box[0], up1), run_time=0.35)
        self.in_box[0] = up1
        self.fill("ms", r"+\tfrac{1}{2}", C_MS, rows=(0,), src=up1, rt=0.45)
        # e2 tries ↑ (+½) too
        c.until(t2)
        up2 = spin_arrow(b, True, C_ACC, dx=0.2)
        up2.shift(UP * b.width * 1.05)
        self.sfx("pop", -12)
        try_ms = self.val(1, "ms", r"+\tfrac{1}{2}", C_ACC)
        self.play(FadeOut(self.in_box[1], shift=UP * 0.3), FadeIn(up2, shift=UP * 0.3),
                  ReplacementTransform(self.pv[(1, "ms")], try_ms), run_time=0.4)
        self.pv[(1, "ms")] = try_ms
        self.in_box[1] = None
        # all four columns the same → red "="
        c.until(t3)
        reds = [self.link(k, "=", C_BAD) for k in ("n", "l", "ml", "ms")]
        old = list(self.eqs)
        self.sfx("thud", -12)
        self.play(*[FadeOut(e) for e in old], LaggedStart(*[FadeIn(e, scale=1.6) for e in reds], lag_ratio=0.2),
                  *[self.slot[(1, k)].animate.set_stroke(C_BAD, width=5) for k, _, _ in COLS],
                  run_time=0.7)
        self.remove(*old)
        self.eqs = reds
        self.play(up2.animate.shift(DOWN * b.width * 0.75), run_time=0.3, rate_func=rush_into)
        # Pauli says no: bounce + ✗
        c.until(t4)
        xm = x_mark(r=0.22).move_to(b.get_top() + UP * 0.45 + RIGHT * 0.55).set_z_index(12)
        self.sfx("pop", -8)
        self.play(up2.animate.shift(UP * b.width * 0.9).set_color(C_BAD), FadeIn(xm, scale=0.4),
                  Wiggle(self.status, scale_value=1.0), run_time=self.step(c, 0.5))
        self.up2, self.px = up2, xm
        self.tail(c)

    # ------------------------------------------------------------------ spin: m_s must differ
    def beat_spin(self, c):
        b = self.st["box"]
        up2, xm = self.up2, self.px
        self.play(FadeOut(xm), *[self.slot[(1, k)].animate.set_stroke(col, width=4) for k, _, col in COLS],
                  FadeOut(self.eqs[3]), run_time=c.t(0.05))
        self.remove(self.eqs[3])
        c.until(self.on(c, 0, 0.04, -1.2))        # "… ስፒኑ መለየት አለበት"
        self.sfx("whoosh", -12)
        flip = spin_arrow(self.st["box"], False, C_ACC, dx=0.2).move_to(up2)
        self.play(Transform(up2, flip), run_time=0.6)
        ask = self.val(1, "ms", "?", C_ACC)
        self.play(ReplacementTransform(self.pv[(1, "ms")], ask), run_time=0.3)
        self.pv[(1, "ms")] = ask
        c.until(self.on(c, 1, 0.4, 0.1))          # "አንዱ አዎንታዊ ግማሽ"
        self.play(Indicate(self.pv[(0, "ms")], color=WHITE, scale_factor=1), Indicate(self.in_box[0], color=WHITE,
                                                                                     scale_factor=1), run_time=0.6)
        c.until(self.on(c, 2, 0.68, 0.1))         # "ሌላው አሉታዊ ግማሽ"
        dn = spin_arrow(b, False, C_MS)
        self.sfx("ding", -12)
        self.play(ReplacementTransform(up2, dn), run_time=0.45)
        self.in_box[1] = dn
        self.fill("ms", r"-\tfrac{1}{2}", C_MS, rows=(1,), src=dn, rt=0.45)
        ne = self.link("ms", r"\ne", C_MS)
        sets = VGroup(qset("e_1:\\ ", "+", fs(40)), qset("e_2:\\ ", "-", fs(40))).arrange(DOWN, buff=0.16,
                                                                                     aligned_edge=LEFT)
        self.play(FadeIn(ne, scale=1.6), *[e.animate.set_color(C_ACC) for e in self.eqs[:3]], run_time=0.35)
        self.swap_status(pill(sets, C_MS, pad=(0.5, 0.3)), rt=0.4)
        self.eqs = self.eqs[:3] + [ne]
        self.play(Circumscribe(VGroup(self.slot[(0, "ms")], self.slot[(1, "ms")]), color=C_MS, buff=0.1),
                  run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ box: one orbital holds at most two
    def beat_box(self, c):
        b = self.st["box"]
        c.until(self.on(c, 1, 0.2, 0.1))          # "አንድ ኦርቢታል"
        self.play(Circumscribe(b, color=C_ACC, buff=0.1), run_time=0.6)
        c.until(self.on(c, 2, 0.38, 0.15))        # "ቢበዛ"
        e3 = electron(0.1).move_to(b.get_top() + UP * 1.0).set_z_index(9)
        q = lat("?", fs(36), weight=BOLD, color=C_ACC).next_to(e3, RIGHT, buff=0.08)
        self.sfx("pop", -12)
        self.play(FadeIn(e3, shift=DOWN * 0.3), FadeIn(q), run_time=0.35)
        opts = row_of([mt(r"+\tfrac{1}{2}", fs(40), C_MS), x_mark(r=0.14), mt(r"-\tfrac{1}{2}", fs(40), C_MS),
                       x_mark(r=0.14), am("ሁለቱም ተይዘዋል", fs(26), color=INK, weight=BOLD)], buff=0.16)
        self.swap_status(pill(opts, C_BAD), rt=0.35)
        self.play(e3.animate.move_to(b.get_top() + UP * 0.12), FadeOut(q), run_time=0.35, rate_func=rush_into)
        self.sfx("thud", -12)
        xm = x_mark(r=0.2).next_to(e3, RIGHT, buff=0.1).set_z_index(12)
        self.play(e3.animate.shift(UP * 1.0 + RIGHT * 0.4).set_opacity(0), FadeIn(xm, scale=0.4), run_time=0.5)
        self.remove(e3)
        c.until(self.on(c, 3, 0.5, 0.1))          # "ሁለት ኤሌክትሮኖችን ብቻ"
        mx = row_of([am("1 orbital", fs(30), color=INK, weight=BOLD), mt(r"\Rightarrow", fs(40)),
                     am("ቢበዛ 2 electrons", fs(30), color=C_ACC, weight=BOLD)], buff=0.18)
        arr = VGroup(spin_arrow(Square(side_length=0.5), True, C_MS), spin_arrow(Square(side_length=0.5), False, C_MS))
        mx.add(arr)
        mx.arrange(RIGHT, buff=0.18)
        self.sfx("ding", -12)
        self.swap_status(pill(mx, C_ACC), rt=0.4)
        self.play(FadeOut(xm), Flash(b, color=C_ACC, line_length=0.2, num_lines=12, flash_radius=0.8),
                  run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None and tag in self.mobjects:
            self.play(FadeOut(tag), run_time=0.2)
            self.remove(tag)
        sz = 22 if PORTRAIT else 24
        m = sz + 8
        chips = {
            "A": [mt(r"m_l=0,\ 0", m, C_ML), am("(1s) — አንድ ናቸው", sz, color=INK, weight=BOLD)],
            "C": [qset("", "+", m), am("ሁለቴ", sz, color=INK, weight=BOLD), lat("Pauli", sz, color=C_PAULI, weight=BOLD),
                  x_mark(r=0.13)],
            "D": [mt(r"n,\,l,\,m_l,\,m_s", m, INK), am("ሁሉም አንድ", sz, color=INK, weight=BOLD),
                  lat("Pauli", sz, color=C_PAULI, weight=BOLD), x_mark(r=0.13)],
        }
        for n, L_ in enumerate(("A", "C", "D")):
            i = "ABCD".index(L_)
            c.until(c.onset(n, 0.05 + 0.33 * n) - 0.05)
            chip = self.row_chip(i, chips[L_], C_BAD, cover=0.6)
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        c.until(c.onset(2, 0.7) + 1.3)
        good = self.row_chip(1, [qset("", "+", m), am("እና", sz, color=INK, weight=BOLD), qset("", "-", m)], C_ACC,
                             cover=0.6)
        self.sfx("ding", -12)
        self.play(FadeIn(good, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ tip cards
    def tip_rows(self, short=False):
        sz = 34 if short else 36
        box = self.mini_box(0, 0.62)
        box.add(spin_arrow(box[0], True, C_MS), spin_arrow(box[0], False, C_MS))
        r1 = row_of([box, am("አንድ orbital", sz, color=INK, weight=BOLD), mt(r"\Rightarrow", 44),
                     mt(r"n,\ l,\ m_l", 48, C_ACC), am("አንድ", sz, color=INK, weight=BOLD)], buff=0.25)
        r2 = row_of([mt("m_s", 52, C_MS), mt(r"+\tfrac{1}{2}\ \&\ -\tfrac{1}{2}", 48, C_MS),
                     am("ተቃራኒ", sz, color=INK, weight=BOLD)], buff=0.3)
        return [r1, r2]

    def beat_tip(self, c, marks):
        g = self.card("የፈተና ምክር" if c.id == "tip" else "አስታውሱ", self.tip_rows(c.id != "tip"))
        box, content = g
        for m in content[1:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for k, t in enumerate(marks, 1):
            c.until(t)
            self.sfx("pop", -12)
            self.play(content[k].animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(content[2], color=C_MS, buff=0.08), run_time=self.step(c, 0.9))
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
        self.build_question(Q, highlight=("CORRECT",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts1", subtitle=False) as c:
            self.beat_opts(c, (0, 1))
        with self.cue("opts2", subtitle=False) as c:
            self.beat_opts(c, (2, 3))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("config") as c:
            self.clear(c.t(0.05))
            self.beat_config(c)
        with self.cue("shared") as c:
            self.beat_shared(c)
        with self.cue("pauli") as c:
            self.beat_pauli(c)
        with self.cue("spin") as c:
            self.beat_spin(c)
        with self.cue("box") as c:
            self.beat_box(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, (self.at(c, "በአንድ", 0.15), self.on(c, 5, 0.72, 0.15, gap=0.35)))
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 12, "electrons በመጋራት የሚፈጠረው bond")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("CORRECT",))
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
        with self.cue("tt_shared") as c:
            self.beat_shared(c, tt=True)
        with self.cue("tt_pauli") as c:
            self.beat_pauli(c, tt=True)
        with self.cue("spin") as c:
            self.beat_spin(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c, (self.on(c, 1, 0.25, 0.15), self.on(c, 2, 0.6, 0.15)))
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            _cta(self, c, 12)
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
