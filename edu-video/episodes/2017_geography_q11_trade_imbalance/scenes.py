"""2017 E.C. Geography · Question 11 — how a trade imbalance hurts an economy: it encourages job outsourcing to
foreign countries (C).

No key is published for this paper; answer determined independently (see question.md). Balance of trade = exports −
imports. The harmful imbalance is a trade deficit (imports > exports): cheap imports crowd out domestic producers,
factories weaken and move production (and the jobs) abroad; foreign currency runs short and external debt grows.
A is the opposite (a deficit means more consumption of foreign goods), B (the trap) sounds like a problem but a
deficit means reliance on imports, and D (attracting workers) is a sign of a growing economy.
What the animation shows:
    * HOOK: "TRADE IMBALANCE" with a small scale that wobbles both ways; two neutral plates — a factory with workers
      on a dashed arrow to a foreign city ("jobs abroad?") and a village sending crates out ("export reliance?").
      Both carry a "?"; neither is marked.
    * TRAP: option B is boxed, the card shrinks; a pill agrees that leaning on exports sounds like a problem, then
      turns into "the harmful imbalance = import > export (a deficit)" with a tipped mini scale.
    * DEFINE: a two-pan scale between our country and abroad; export crates (lime) leave the village onto the left
      pan, import crates (orange) come from abroad onto the right pan; live readouts X, M and X − M = 0, level.
    * DEFICIT: four more import crates land: M 5 → 9, X − M 0 → −4, the scale tips to the import side,
      "trade deficit" stamp.
    * JOBS: cheap import crates flood our market; two domestic factories dim ("weaken"); one factory moves over the
      border to abroad, its three home workers vanish and three foreign workers appear there (live job counters
      here 6 → 3, abroad 0 → 3), "outsourcing" arrow.
    * DEBT: our foreign-currency coin stack pays the import bill (8 → 2), the external-debt bar rises.
    * WHY: the card shrinks to the left and a chip beside each wrong row says why (A: foreign goods consumed ·
      B: reliance is on imports · D: attracting workers = growth), then C's chip: factory → abroad.
Colours: exports lime · imports orange · balance pink · our country amber · abroad blue · factories violet ·
workers/jobs cyan · foreign currency gold · debt / deficit rose · option key words peach; correct yellow, wrong red
marks from the kit.
The trap, define, deficit, jobs, debt, why, tip and recap beats appear only in the 16:9 cut.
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
sys.path.insert(0, str(HERE))
from thumbnails import (C_ABR, C_BAL, C_CASH, C_DEBT, C_EXP, C_FAC, C_HOME, C_IMP, C_JOB, C_KEY,  # noqa: E402
                        SCALE_GEOM, balance, city, coin, crate, factory, slot, village, worker)

SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

VERDICT = {"A": False, "B": False, "C": True, "D": False}
RECAP = ["import > export (ጉድለት)",
         "ፋብሪካዎች ይዳከማሉ",
         "ሥራ ወደ ውጭ → መልሱ C"]
# per-phrase kit beats: lock their steps to the narrator's words
MARKS = {"recap": ("ገቢ ንግድ", "ፋብሪካዎች", "ሥራ ወደ"),
         "why": ("የሚበዛው", "ጥገኝነቱ", "ሠራተኛን"),
         "outro": ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም")}
KEY = {"A": "domestic products", "B": "export", "C": "job outsourcing", "D": "labor migration"}
DIMF = "#475569"      # a weakened factory
DARKW = "#1E293B"

_vs.SUB_COLOURS += [(r"trade imbalance|balance of trade", C_BAL), (r"\bexports?\b", C_EXP),
                    (r"\bimports?\b", C_IMP), (r"trade deficit", C_DEBT), (r"\(outsourcing\)", C_JOB),
                    (r"foreign currency", C_CASH), (r"external debt", C_DEBT)]


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(text):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in text)


def txt(text, size, color=INK, weight=BOLD):
    return (am if is_am(text) else lat)(text, size, color=color, weight=weight)


def row_of(parts, size, buff=0.14):
    """mixed Amharic / Latin pieces: (text, colour) tuples or ready mobjects, left → right."""
    items = [p if isinstance(p, Mobject) else txt(p[0], size, p[1]) for p in parts]
    return VGroup(*items).arrange(RIGHT, buff=buff)


def label2(a, e, color, sa=26, se=18, buff=0.04):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=DIM)).arrange(DOWN, buff=buff)


def pill(parts, color, size=26, fill=BG):
    t = row_of(parts, size, buff=0.15)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.4, height=t.height + 0.28, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def plate(w, h, color=DIM):
    return RoundedRectangle(corner_radius=0.22, width=w, height=h, stroke_color=color, stroke_width=3,
                            fill_color=C_PANEL, fill_opacity=1)


def phrase_onsets(path, gap=0.22, margin=2.5):
    """Phrase starts and the end of the voice. The kit's fixed -38 dB gate finds only the first onset in these files
    (they sit on a raised noise floor), so the gate is set relative to the file's own floor."""
    y, sr = _sf.read(str(path))
    if y.ndim > 1:
        y = y.mean(axis=1)
    hop = int(0.01 * sr)
    n = len(y) // hop
    r = 20 * np.log10(np.sqrt(np.mean(y[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    rs = np.convolve(r, np.ones(5) / 5, mode="same")
    body = rs[rs > -50]
    if not len(body):
        return [], None
    voiced = rs > np.percentile(body, 20) + margin
    out, run, prev = [], 10 ** 6, False
    for i, v in enumerate(voiced):
        if v and not prev and run * 0.01 >= gap:
            out.append(i * 0.01)
        run = 0 if v else run + 1
        prev = v
    idx = np.nonzero(voiced)[0]
    return out, ((idx[-1] + 1) * 0.01 if len(idx) else None)


def counter(fn, color, size, z=20):
    """a live whole number (fn() → value) whose digits keep their z-index after every rebuild."""
    num = DecimalNumber(fn(), num_decimal_places=0, font_size=size, color=color)

    def upd(m):
        m.set_value(fn())
        for sub in m.get_family():
            sub.set_z_index(z)
    num.add_updater(upd)
    return num


def tilt_of(x, m):
    """the scale's beam angle: heavier side down (imports on the right)."""
    return float(np.clip((x - m) * 0.055, -0.27, 0.27))


def mini_scale(h=0.7, x=2, m=4):
    """a small static tipped scale (icon)."""
    return balance(tilt_of(x, m), x, m).scale_to_fit_height(h)


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q11"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing: onsets relative to the file's floor
    def _ons(self, cid, gap=0.22):
        cache = self.__dict__.setdefault("_ons_cache", {})
        key = (cid, gap)
        if key not in cache:
            info = self.durs.get(cid)
            p = self.EPISODE / "audio" / info["file"] if info else None
            cache[key] = phrase_onsets(p, gap=gap) if p is not None and p.exists() else ([], None)
        return cache[key]

    @contextmanager
    def cue(self, cid, subtitle=True):
        with super().cue(cid, subtitle) as c:
            o, _ = self._ons(cid)
            if cid in ("pause", "tt_pause"):      # the 3-2-1 steps on the last three phrase onsets
                if len(o) >= 3:
                    c.onsets = o[-3:]
            elif cid in MARKS:
                c.onsets = [self.at(c, m, 0.0) for m in MARKS[cid]]
            yield c

    def at(self, c, marker, early=0.08):
        """seconds into cue c where the narrator reaches `marker`: its share of the text spread over the voiced span
        (first onset → end of voice), snapped to the nearest phrase onset within 0.7 s."""
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(marker)
        if i < 0:
            print(f"[q11] WARNING: marker {marker!r} not in cue {c.id}", flush=True)
            i = 0
        ons, end = self._ons(c.id)
        if ons and end:
            t = ons[0] + (end - ons[0]) * i / max(1, len(tts))
            near = min(ons, key=lambda o: abs(o - t))
            if abs(near - t) < 0.7:
                t = near
        else:
            t = c.dur * i / max(1, len(tts))
        return max(0.0, t - early)

    def tail(self, c, frac=0.5):
        self.wait(max(FPS, c.left(frac)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def step(self, c, rt):
        """a run_time that never runs past the voice."""
        return max(FPS, min(rt, c.left(0.6)))

    def header(self, parts, size=38, y=None):
        h = row_of(parts, size, buff=0.2)
        fit(h, L["max_w"] - 0.3)
        return h.move_to(P(L["cx"], (4.75 if PORTRAIT else 3.35) if y is None else y))

    def swap_header(self, new, rt=0.4):
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2), run_time=rt)
            self.remove(old)
        else:
            self.play(FadeIn(new, shift=DOWN * 0.2), run_time=rt)
        self.hdr = new

    # ------------------------------------------------------------------ hook: jobs abroad or export reliance?
    def jobs_plate(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        fac = factory(0.75).move_to(c0 + LEFT * (w / 2 - 0.95) + DOWN * 0.05)
        ws = VGroup(*[worker(0.42) for _ in range(3)]).arrange(RIGHT, buff=0.05).next_to(fac, DOWN, buff=0.08)
        cty = city(0.95).move_to(c0 + RIGHT * (w / 2 - 0.9) + DOWN * 0.15)
        arr = DashedVMobject(Arrow(fac.get_right() + RIGHT * 0.1, cty.get_left() + LEFT * 0.1, buff=0.05, color=INK,
                                   stroke_width=6), num_dashes=10)
        lab = label2("ሥራዎች ወደ ውጭ", "jobs abroad", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(cty, UP, buff=0.05)
        g = VGroup(pl, fac, ws, cty, arr, lab, qm)
        g.parts = dict(pl=pl, fac=fac, ws=ws, cty=cty, arr=arr, lab=lab, qm=qm)
        return g

    def export_plate(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        vil = village(0.95).move_to(c0 + LEFT * (w / 2 - 1.0) + DOWN * (h / 2 - 0.65))
        a_end = c0 + RIGHT * (w / 2 - 0.35) + UP * 0.2 + DOWN * (h / 2 - 0.85)
        arr = DashedVMobject(Arrow(vil.get_right() + RIGHT * 0.15 + UP * 0.2, a_end, buff=0, color=INK,
                                   stroke_width=6), num_dashes=10)
        crs = VGroup(*[crate(0.55, C_EXP) for _ in range(3)]).arrange(RIGHT, buff=0.06)
        crs.next_to(vil, UP, buff=0.1).shift(RIGHT * 0.2)
        lab = label2("በ export ላይ ጥገኝነት", "export reliance", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(a_end, UP, buff=0.15).shift(LEFT * 0.2)
        g = VGroup(pl, vil, arr, crs, lab, qm)
        g.parts = dict(pl=pl, vil=vil, arr=arr, crs=crs, lab=lab, qm=qm)
        return g

    def beat_hook(self, c):
        tl = ValueTracker(0.0)
        s_ic = 0.42 if PORTRAIT else 0.48
        tt = lat("TRADE IMBALANCE", 56 if PORTRAIT else 66, color=C_BAL, weight=BOLD)
        ic0 = balance(0.0).scale(s_ic)
        title = VGroup(ic0, tt).arrange(RIGHT, buff=0.3)
        fit(title, L["max_w"])
        title.move_to(P(L["cx"], 4.75) if PORTRAIT else P(0, 2.95))
        anchor = ic0.get_bottom()
        s_fit = ic0.height / balance(0.0).height
        icon = always_redraw(lambda: balance(tl.get_value()).scale(s_fit, about_point=ORIGIN).shift(anchor))
        if PORTRAIT:
            A, B = self.jobs_plate(5.6, 2.75), self.export_plate(5.6, 2.75)
            A.move_to(P(L["cx"], 2.35))
            B.move_to(P(L["cx"], -0.95))
            vs = am("ወይስ", 34, color=C_ACC, weight=BOLD).move_to(P(L["cx"], 0.7)).set_z_index(5)
        else:
            A, B = self.jobs_plate(5.3, 3.3), self.export_plate(5.3, 3.3)
            A.move_to(P(-3.6, -0.35))
            B.move_to(P(3.6, -0.35))
            vs = am("ወይስ", 40, color=C_ACC, weight=BOLD).move_to(P(0, -0.35))
        a, b = A.parts, B.parts
        self.sfx("whoosh", -8)
        self.play(FadeIn(icon), FadeIn(tt, shift=UP * 0.2), run_time=min(0.8, max(0.4, c.t(0.08))))
        self.until_at(c, "ሲዛባ", 0.1)
        self.sfx("boing", -14)
        self.play(tl.animate.set_value(0.26), run_time=0.35, rate_func=rate_functions.ease_out_sine)
        self.play(tl.animate.set_value(-0.26), run_time=0.5, rate_func=rate_functions.ease_in_out_sine)
        self.play(tl.animate.set_value(0.12), run_time=0.4, rate_func=rate_functions.ease_in_out_sine)
        self.until_at(c, "ሥራዎች", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(a["pl"]), FadeIn(a["lab"], shift=DOWN * 0.1), FadeIn(a["fac"]), FadeIn(a["ws"]),
                  FadeIn(a["cty"]), run_time=0.4)
        self.sfx("whoosh", -14)
        mv = VGroup(a["fac"], a["ws"])
        self.play(Create(a["arr"]), mv.animate.shift(RIGHT * 0.55).set_opacity(0.55), run_time=0.7)
        self.play(FadeIn(a["qm"], scale=0.5), run_time=0.3)
        self.until_at(c, "ወይስ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(vs, scale=1.3), FadeIn(b["pl"]), FadeIn(b["lab"], shift=DOWN * 0.1), FadeIn(b["vil"]),
                  FadeIn(b["crs"], shift=UP * 0.1), run_time=0.45)
        self.until_at(c, "በወጪ", 0.1)
        self.sfx("whoosh", -14)
        self.play(Create(b["arr"]), b["crs"].animate.shift(RIGHT * 1.3), run_time=0.7)
        self.play(FadeIn(b["qm"], scale=0.5), run_time=0.3)
        self.play(Wiggle(a["qm"]), Wiggle(b["qm"]), run_time=max(0.3, min(0.9, c.left(0.7))))
        self.hook = VGroup(icon, tt, A, B, vs)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("trade imbalance", "negatively"))
        for g in self.q_hl:
            g.set_color(C_ACC)
        self.q_ti, self.q_neg = VGroup(), VGroup()
        for line in self.q_stem:
            for w, grp in (("trade imbalance", self.q_ti), ("negatively", self.q_neg)):
                g = find_word(line, w)
                if g is not None and not len(grp):
                    grp.add(g)
        if not len(self.q_ti):       # wrapped over a line break: word by word
            for line in self.q_stem:
                for w in ("trade", "imbalance"):
                    g = find_word(line, w)
                    if g is not None:
                        self.q_ti.add(g)

    def build_question(self, *a, **k):
        card = super().build_question(*a, **k)
        if not PORTRAIT:   # stem + four rows: leave room for a two-line subtitle under row D
            card.scale(0.93, about_edge=UP)
        return card

    def row_words(self, row, phrase):
        out = VGroup()
        for line in row[2]:
            g = find_word(line, phrase)
            if g is not None:
                return VGroup(g)
        for w in phrase.split():
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.33))
        if len(self.q_ti):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_ti, color=C_BAL, buff=0.06), run_time=0.6)
        self.until_at(c, "በአሉታዊ", 0.1)
        if len(self.q_neg):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_neg, color=C_ACC, buff=0.06), run_time=self.step(c, 0.9))
        self.tail(c)

    def beat_rows(self, c, items):
        """items: (row index, marker or None); each row slides in when the narrator reaches its letter."""
        for i, mk in items:
            if mk:
                self.until_at(c, mk, 0.05)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(len(self.opts)):
                if j != i:
                    self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.35)
            g = self.row_words(row, KEY["ABCD"[i]])
            if len(g):
                self.play(g.animate.set_color(C_KEY), run_time=0.3)
        self.tail(c, 0.7)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)

    CARD_K = 0.8

    def restore_card(self):
        """undo the trap's shrink (beat_answer only re-positions the card)."""
        if getattr(self, "q_shrunk", False):
            self.qcard.scale(1 / self.CARD_K, about_edge=UP)
            self.q_shrunk = False

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)
            r[1].set_color(C_ACCENT)
            r[2].set_color(INK)

    # ------------------------------------------------------------------ trap: option B (YouTube)
    def beat_trap(self, c):
        B = self.opts[1]
        k = self.CARD_K
        self.sfx("pop", -12)
        self.q_shrunk = True
        self.play(self.qcard.animate.scale(k, about_edge=UP), run_time=0.35)
        self.until_at(c, "ቢ ነው", 0.1)
        self.play(B[0].animate.set_stroke(C_ACC, width=5), B[1].animate.set_color(C_ACC),
                  *[self.opts[j].animate.set_opacity(0.4) for j in (0, 2, 3)], run_time=0.35)
        rel = self.row_words(B, "reliance on export")
        if not len(rel):
            rel = B[2]
        ul = Line(rel.get_corner(DL) + DOWN * 0.06, rel.get_corner(DR) + DOWN * 0.06, color=C_EXP, stroke_width=5)
        self.sfx("pop", -10)
        self.play(Create(ul), run_time=0.35)
        sz = 26
        y = self.qcard.get_bottom()[1] - 0.5
        self.until_at(c, "በወጪ", 0.1)
        crs = VGroup(*[crate(0.5, C_EXP) for _ in range(2)]).arrange(RIGHT, buff=0.04)
        out = VGroup(crs, lat("→", sz + 4, color=C_EXP, weight=BOLD)).arrange(RIGHT, buff=0.08)
        p1 = pill([out, ("በ export ላይ መደገፍ", INK), ("ችግር ይመስላል…", C_ACC)], C_ACC, sz)
        p1.scale_to_fit_height(min(p1.height, 0.66))
        fit(p1, L["max_w"])
        p1.move_to(P(L["cx"], y))
        self.sfx("whoosh", -12)
        self.play(FadeIn(p1, shift=UP * 0.15), run_time=0.45)
        self.until_at(c, "ግን", 0.15)
        p2 = pill([mini_scale(0.55), ("ጎጂው መዛባት", INK), lat("=", sz + 4, weight=BOLD),
                   lat("import > export", sz, color=C_IMP, weight=BOLD), ("(ጉድለት · deficit)", C_DEBT)], C_IMP, sz)
        p2.scale_to_fit_height(p1.height)
        fit(p2, L["max_w"])
        p2.move_to(p1)
        self.sfx("boing", -12)
        self.play(FadeOut(p1, shift=UP * 0.15), FadeIn(p2, shift=UP * 0.15), run_time=0.45)
        self.until_at(c, "ገቢ ንግድ", 0.1)
        self.play(Circumscribe(p2[1][3], color=C_IMP, buff=0.06), run_time=self.step(c, 0.8))
        self.trap_extra = VGroup(ul, p2)
        self.tail(c)

    # ------------------------------------------------------------------ the trade scale (define + deficit, 16:9)
    def scale_stage(self, pos, s, x0=0, m0=0):
        S = dict(pos=np.array(pos), s=s, xv=ValueTracker(x0), mv=ValueTracker(m0), xn=ValueTracker(x0),
                 mn=ValueTracker(m0))

        def build():
            t = tilt_of(S["xv"].get_value(), S["mv"].get_value())
            return balance(t, int(round(S["xn"].get_value())), int(round(S["mn"].get_value()))
                           ).scale(s, about_point=ORIGIN).shift(S["pos"])
        S["live"] = always_redraw(build)
        S["pan_x"] = s * SCALE_GEOM["half"]
        return S

    def fly(self, S, side, n, src, rt, lag=0.2, arc=-0.7, extra=()):
        """n crates from src onto the left (−1, exports) or right (+1, imports) pan. The value trackers (tilt,
        readouts) run during the flight; the stack count steps up when the crates land on their final slots."""
        cnt = S["xn"] if side < 0 else S["mn"]
        val = S["xv"] if side < 0 else S["mv"]
        k0 = int(round(cnt.get_value()))
        xa = S["xv"].get_value() + (n if side < 0 else 0)
        ma = S["mv"].get_value() + (n if side > 0 else 0)
        ta = tilt_of(xa, ma)
        col = C_EXP if side < 0 else C_IMP
        crs = VGroup(*[crate(S["s"] * SCALE_GEOM["cs"] / 0.5, col).move_to(src).set_z_index(9) for _ in range(n)])
        dst = [S["pos"] + S["s"] * slot(side, k0 + j, ta) for j in range(n)]
        self.add(crs)
        self.sfx("whoosh", -16)
        self.play(LaggedStart(*[cr.animate(path_arc=arc).move_to(d) for cr, d in zip(crs, dst)], lag_ratio=lag),
                  val.animate.set_value(val.get_value() + n), *extra, run_time=rt,
                  rate_func=rate_functions.ease_in_out_sine)
        self.drop(crs, rt=0)          # also removes LaggedStart's wrapper group (else the crates stay behind)
        cnt.set_value(k0 + n)
        self.sfx("thud", -18)

    def beat_define(self, c):
        head = self.header([("የንግድ ሚዛን", C_BAL), lat("balance of trade", 30, color=C_BAL, weight=BOLD),
                            lat("= X − M", 38, color=INK, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        S = self.scale_stage(P(0.0, -2.05), 1.2)
        self.S = S
        vil = village(1.5).move_to(P(-5.6, -1.2))
        vl = label2("አገራችን", "our country", C_HOME, 24, 16).next_to(vil, DOWN, buff=0.12)
        cty = city(1.55).move_to(P(5.6, -1.0)).align_to(vil, DOWN)
        cl = label2("ውጭ አገራት", "abroad", C_ABR, 24, 16).next_to(cty, DOWN, buff=0.12)
        lx = label2("ወጪ ንግድ", "exports (X)", C_EXP, 24, 16).move_to(P(-S["pan_x"], -2.45))
        lm = label2("ገቢ ንግድ", "imports (M)", C_IMP, 24, 16).move_to(P(S["pan_x"], -2.45))
        xv, mv = S["xv"], S["mv"]
        rx = VGroup(lat("X =", 34, color=C_EXP, weight=BOLD), counter(lambda: xv.get_value(), C_EXP, 44)
                    ).arrange(RIGHT, buff=0.15)
        rm = VGroup(lat("M =", 34, color=C_IMP, weight=BOLD), counter(lambda: mv.get_value(), C_IMP, 44)
                    ).arrange(RIGHT, buff=0.15)
        rb = VGroup(lat("X − M =", 34, color=C_BAL, weight=BOLD),
                    counter(lambda: xv.get_value() - mv.get_value(), C_BAL, 44)).arrange(RIGHT, buff=0.15)
        ro = VGroup(rx, rm, rb).arrange(RIGHT, buff=0.9).move_to(P(0, 2.3))
        for r in ro:   # keep the numbers' left edge put while the value changes
            r[1].next_to(r[0], RIGHT, buff=0.15)
        self.play(FadeIn(S["live"]), FadeIn(vil, shift=UP * 0.2), FadeIn(vl), FadeIn(cty, shift=UP * 0.2),
                  FadeIn(cl), run_time=0.5)
        self.until_at(c, "በወጪ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(lx, shift=UP * 0.1), FadeIn(rx), run_time=0.3)
        self.fly(S, -1, 5, vil.get_top() + UP * 0.2, 1.1)
        self.until_at(c, "በገቢ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(lm, shift=UP * 0.1), FadeIn(rm), run_time=0.3)
        self.fly(S, 1, 5, cty.get_top() + UP * 0.2, 1.1, arc=0.7)
        self.until_at(c, "ልዩነት", 0.15)
        self.sfx("ding", -12)
        self.play(FadeIn(rb, shift=UP * 0.1), run_time=0.35)
        lvl = am("ሚዛናዊ · balanced", 26, color=C_BAL, weight=BOLD).next_to(rb, DOWN, buff=0.2)
        self.play(FadeIn(lvl, shift=UP * 0.1), Circumscribe(rb, color=C_BAL, buff=0.08),
                  run_time=self.step(c, 0.8))
        self.dfn = dict(vil=vil, cty=cty, rx=rx, rm=rm, rb=rb, lvl=lvl, lx=lx, lm=lm)
        self.tail(c)

    def beat_deficit(self, c):
        S, D = self.S, self.dfn
        self.play(FadeOut(D["lvl"]), run_time=0.2)
        # four more imports, two by two
        for _ in range(2):
            self.fly(S, 1, 2, D["cty"].get_top() + UP * 0.2, 0.75, lag=0.25, arc=0.7)
        self.until_at(c, "የንግድ ጉድለት", 0.15)
        stamp = pill([("የንግድ ጉድለት", C_DEBT), lat("· trade deficit", 24, color=C_DEBT, weight=BOLD)], C_DEBT, 28)
        stamp.next_to(D["rb"], DOWN, buff=0.2)
        self.sfx("thud", -12)
        self.play(FadeIn(stamp, scale=1.4), D["rb"].animate.set_color(C_DEBT), run_time=0.4)
        self.play(Circumscribe(D["rb"], color=C_DEBT, buff=0.08), run_time=0.6)
        self.until_at(c, "ሚዛኑ", 0.1)
        px = S["pan_x"]
        tip = CurvedArrow(P(px + 1.55, 0.75), P(px + 1.2, -0.95), angle=-PI / 3, color=C_IMP, stroke_width=7)
        tl = am("ያዘነብላል", 24, color=C_IMP, weight=BOLD).next_to(tip, RIGHT, buff=0.1)
        self.sfx("whoosh", -12)
        self.play(Create(tip), FadeIn(tl, shift=DOWN * 0.1), Indicate(D["lm"], color=C_IMP, scale_factor=1.1),
                  run_time=0.6)
        self.play(Wiggle(tl), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ jobs: cheap imports, factories move abroad
    def jobs_stage(self, J):
        g0 = J["g"]
        gh = Line(P(J["x0"], g0), P(J["bx"] - 0.35, g0), stroke_color="#475569", stroke_width=5)
        ga = Line(P(J["bx"] + 0.35, g0), P(J["x1"], g0), stroke_color="#475569", stroke_width=5)
        border = DashedLine(P(J["bx"], g0 - 0.2), P(J["bx"], J["btop"]), dash_length=0.15, color=DIM, stroke_width=3)
        facs, crews = VGroup(), VGroup()
        for x in J["fx"]:
            f = factory(J["fs"]).move_to(P(x, 0)).align_to(P(0, J["fy"]), DOWN)
            facs.add(f)
            crews.add(VGroup(*[worker(J["ws"]) for _ in range(3)]).arrange(RIGHT, buff=0.05)
                      .move_to(P(x, 0)).align_to(P(0, g0), DOWN))
        cty = city(J["cs"]).move_to(P(J["cx"], 0)).align_to(P(0, g0), DOWN)
        lh = label2("አገራችን", "our country", C_HOME, J["lsz"], J["lsz"] - 8).move_to(P(J["lhx"], g0 - 0.38))
        la = label2("ውጭ አገራት", "abroad", C_ABR, J["lsz"], J["lsz"] - 8).move_to(P(J["lax"], g0 - 0.38))
        self.jh, self.ja = ValueTracker(6), ValueTracker(0)
        rh = VGroup(worker(0.42 * J["rk"]), am("ሥራዎች እዚህ", J["rsz"], color=C_JOB, weight=BOLD),
                    counter(lambda: self.jh.get_value(), C_JOB, J["rsz"] + 14)).arrange(RIGHT, buff=0.15)
        ra = VGroup(worker(0.42 * J["rk"], C_ABR), am("ሥራዎች ውጭ", J["rsz"], color=C_ABR, weight=BOLD),
                    counter(lambda: self.ja.get_value(), C_ABR, J["rsz"] + 14)).arrange(RIGHT, buff=0.15)
        rh.move_to(P(*J["rh"]))
        ra.move_to(P(*J["ra"]))
        for r in (rh, ra):
            r[2].next_to(r[1], RIGHT, buff=0.15)
        return dict(gh=gh, ga=ga, border=border, facs=facs, crews=crews, cty=cty, lh=lh, la=la, rh=rh, ra=ra)

    def outsource(self, J, T, rt):
        """the second factory crosses the border; its three home jobs vanish and three appear abroad."""
        f, crew = T["facs"][1], T["crews"][1]
        dst = P(J["ox"], 0)
        new = VGroup(*[worker(J["ws"], C_ABR) for _ in range(3)]).arrange(RIGHT, buff=0.05).move_to(dst).align_to(
            P(0, J["g"]), DOWN)
        start = f.get_top() + UP * J["ay"]
        arc = CurvedArrow(start, P(J["ox"], f.get_top()[1] + J["ay"]), angle=-J["arc"], color=C_JOB, stroke_width=6,
                          tip_length=0.22)
        ot = lat("outsourcing", J["rsz"], color=C_JOB, weight=BOLD).next_to(arc, UP, buff=0.08)
        if not J["olab"]:
            ot.set_opacity(0)
        self.sfx("whoosh", -10)
        self.play(Create(arc), FadeIn(ot, shift=DOWN * 0.1),
                  f.animate(path_arc=-J["arc"]).move_to(P(J["ox"], f.get_y())),
                  LaggedStart(*[FadeOut(w, shift=DOWN * 0.3) for w in crew], lag_ratio=0.2),
                  self.jh.animate.set_value(3), run_time=rt)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.3) for w in new], lag_ratio=0.2),
                  f.body.animate.set_fill(C_FAC), f.teeth.animate.set_fill(C_FAC), f.wins.animate.set_fill("#FEF3C7"),
                  f.smoke.animate.set_opacity(0.8), self.ja.animate.set_value(3), run_time=0.6)
        return VGroup(arc, ot, new)

    JL = dict(g=-1.7, x0=-6.7, x1=6.7, bx=0.2, btop=2.0, fx=(-3.75, -1.65), fs=1.25, fy=-0.95, ws=0.5, cx=5.4,
              cs=1.55, lhx=-3.5, lax=3.7, lsz=24, rk=1.0, rsz=26, rh=(-3.4, 2.35), ra=(3.6, 2.35), ox=2.55, olab=True, arc=PI / 2.6, ay=0.15)
    JP = dict(g=-1.75, x0=-3.4, x1=2.8, bx=-0.1, btop=0.2, fx=(-2.65, -1.35), fs=0.85, fy=-1.2, ws=0.36, cx=2.15,
              cs=0.9, lhx=-2.0, lax=1.45, lsz=20, rk=0.8, rsz=22, rh=(-1.95, 0.7), ra=(1.35, 0.7), ox=0.9, olab=False, arc=PI / 5, ay=-0.25)

    def beat_jobs(self, c):
        J = self.JL
        head = self.header([("ጉድለት ሲኖር", C_DEBT), lat("· with a trade deficit", 28, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.03))
        T = self.jobs_stage(J)
        mkt = village(1.05).move_to(P(-5.75, 0)).align_to(P(0, J["g"]), DOWN)
        self.play(Create(T["gh"]), Create(T["ga"]), Create(T["border"]), FadeIn(mkt), FadeIn(T["facs"]),
                  FadeIn(T["crews"]), FadeIn(T["cty"]), FadeIn(T["lh"]), FadeIn(T["la"]), FadeIn(T["rh"]),
                  FadeIn(T["ra"]), run_time=0.45)
        # cheap imports flood our market
        flow = Arrow(P(4.6, 1.25), P(-4.6, 1.25), buff=0, color=C_IMP, stroke_width=7,
                     max_tip_length_to_length_ratio=0.05)
        tag = pill([crate(0.42, C_IMP), ("ርካሽ የውጭ ዕቃ", C_IMP), lat("· cheap imports", 20, color=DIM, weight=BOLD)],
                   C_IMP, 24).move_to(P(0.2, 1.75))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(flow), FadeIn(tag, shift=LEFT * 0.2), run_time=0.45)
        spots = [P(-6.2 + 0.45 * k, J["g"] + 0.22) for k in range(3)] + [P(-5.98 + 0.45 * k, J["g"] + 0.66)
                                                                          for k in range(2)]
        crs = VGroup(*[crate(0.88, C_IMP).move_to(T["cty"].get_top() + UP * 0.25).set_z_index(8) for _ in spots])
        self.add(crs)
        t_fac = self.at(c, "የአገር", 0.1)
        rt = max(0.8, min(2.2, t_fac - c.elapsed - 0.1))
        self.play(LaggedStart(*[cr.animate(path_arc=0.9).move_to(s) for cr, s in zip(crs, spots)], lag_ratio=0.25),
                  run_time=rt, rate_func=rate_functions.ease_in_out_sine)
        self.sfx("thud", -16)
        # our factories weaken
        self.until_at(c, "ይዳከማሉ", 0.15)
        weak = am("ይዳከማሉ ↓", 26, color=C_DEBT, weight=BOLD).move_to(P(-2.7, 0.62))
        self.sfx("wrong", -16)
        self.play(*[f.body.animate.set_fill(DIMF) for f in T["facs"]], *[f.teeth.animate.set_fill(DIMF)
                                                                         for f in T["facs"]],
                  *[f.wins.animate.set_fill(DARKW) for f in T["facs"]], *[f.smoke.animate.set_opacity(0)
                                                                          for f in T["facs"]],
                  *[cw.animate.set_opacity(0.55) for cw in T["crews"]], FadeIn(weak, shift=DOWN * 0.15), run_time=0.7)
        # production and jobs move abroad
        self.until_at(c, "ምርትና", 0.1)
        self.play(FadeOut(weak), FadeOut(flow), FadeOut(tag), T["crews"][1].animate.set_opacity(1), run_time=0.25)
        self.outsource(J, T, 1.1)
        self.play(Circumscribe(T["rh"], color=C_JOB, buff=0.08), Indicate(T["ra"][2], color=WHITE, scale_factor=1.0),
                  run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ debt: forex runs out, debt grows (16:9)
    def beat_debt(self, c):
        head = self.header([("ሌሎች ጉዳቶች", C_DEBT), lat("· other harms", 28, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        g0 = -1.75
        xs, xd = -4.3, 4.3
        lc = label2("የውጭ ምንዛሬ", "foreign currency", C_CASH, 30, 18).move_to(P(xs, 2.25))
        stack = VGroup(*[Ellipse(width=1.5, height=0.44, fill_color=C_CASH, fill_opacity=1, stroke_color=DARKW,
                                 stroke_width=3).move_to(P(xs, g0 + 0.22 + 0.3 * k)) for k in range(8)])
        nc = ValueTracker(8)
        rc = counter(lambda: nc.get_value(), C_CASH, 60).next_to(stack, LEFT, buff=0.35).align_to(stack, DOWN)
        rc.shift(UP * 0.1)
        bill = VGroup(VGroup(*[crate(0.9, C_IMP) for _ in range(3)]).arrange(RIGHT, buff=0.06),
                      label2("ለ import ክፍያ", "paying for imports", C_IMP, 26, 18)).arrange(DOWN, buff=0.15)
        bill.move_to(P(0.0, -0.9))
        pay = DashedVMobject(CurvedArrow(stack.get_top() + RIGHT * 0.5 + UP * 0.1, bill.get_left() + LEFT * 0.15
                                         + UP * 0.35, angle=-PI / 3, color=C_CASH, stroke_width=5), num_dashes=14)
        ld = label2("የውጭ ዕዳ", "external debt", C_DEBT, 30, 18).move_to(P(xd, 2.25))
        fr = Rectangle(width=1.2, height=3.2, stroke_color=INK, stroke_width=3, fill_color=C_PANEL, fill_opacity=1
                       ).move_to(P(xd, g0 + 1.6))
        dv = ValueTracker(0.15)
        fill = always_redraw(lambda: Rectangle(width=1.06, height=max(0.02, dv.get_value()), fill_color=C_DEBT,
                                               fill_opacity=1, stroke_width=0).move_to(P(xd, g0 + 0.07),
                                                                                       aligned_edge=DOWN))
        up = Arrow(DOWN * 0.7, UP * 0.7, buff=0, color=C_DEBT, stroke_width=10).next_to(fr, RIGHT, buff=0.3)
        self.play(FadeIn(lc), FadeIn(stack), FadeIn(rc), FadeIn(ld), FadeIn(fr), FadeIn(fill), FadeIn(bill),
                  run_time=0.5)
        self.until_at(c, "የውጭ ምንዛሬ", 0.1)
        top6 = list(stack[2:])[::-1]
        self.sfx("whoosh", -12)
        self.play(Create(pay), run_time=0.3)
        self.play(LaggedStart(*[cn.animate(path_arc=-0.8).move_to(bill[0]).scale(0.4).set_opacity(0)
                                for cn in top6], lag_ratio=0.18),
                  nc.animate.set_value(2), run_time=1.4, rate_func=rate_functions.ease_in_out_sine)
        self.drop(*top6, rt=0)
        low = am("እጥረት ↓", 28, color=C_CASH, weight=BOLD).next_to(VGroup(*stack[:2]), UP, buff=0.3)
        self.play(FadeIn(low, shift=DOWN * 0.1), run_time=0.3)
        self.until_at(c, "የውጭ ዕዳ", 0.1)
        self.sfx("whoosh", -12)
        self.play(dv.animate.set_value(2.9), GrowArrow(up), run_time=1.2, rate_func=rate_functions.ease_in_out_sine)
        self.play(Circumscribe(fr, color=C_DEBT, buff=0.08), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail (16:9)
    WHY_K = 0.76

    def side_chip(self, i, parts, color, size=22):
        """a chip just right of (shrunk) option row i — never over the option text."""
        row = self.opts[i][0]
        g = row_of(parts, size, buff=0.12)
        box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.32, height=g.height + 0.22, stroke_color=color,
                               stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
        chip = VGroup(box, g.move_to(box))
        x0, x1 = row.get_right()[0] + 0.2, config.frame_width / 2 - 0.25
        if chip.width > x1 - x0:
            chip.scale_to_fit_width(x1 - x0)
        if chip.height > row.height:
            chip.scale_to_fit_height(row.height)
        return chip.move_to([x0 + chip.width / 2, row.get_y(), 0]).set_z_index(12)

    def beat_why(self, c):
        o = self.opts
        corner = self.qcard.get_corner(UL)
        grp = VGroup(self.qcard, self.answer_grp)
        self.play(grp.animate.scale(self.WHY_K, about_point=corner), run_time=0.35)
        sz = 22
        chips = {
            "A": [crate(0.5, C_IMP), ("የውጭ ዕቃ ፍጆታ ↑", INK)],
            "B": [("ጥገኝነቱ በ", INK), lat("import", sz, color=C_IMP, weight=BOLD), ("ላይ", INK)],
            "D": [worker(0.34), lat("→", sz + 2, weight=BOLD), city(0.32), ("= የሚያድግ ኢኮኖሚ", INK)],
        }
        for n, L_ in enumerate(("A", "B", "D")):
            i = "ABCD".index(L_)
            c.until(c.onset(n, 0.05 + 0.3 * n) - 0.05)
            chip = self.side_chip(i, chips[L_], C_BAD, sz)
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(0.8), FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        c.until(min(c.onset(2, 0.6) + 1.6, c.dur - 1.3))
        good = self.side_chip(2, [factory(0.3), lat("→", sz + 2, color=C_ACC, weight=BOLD), city(0.32),
                                  ("ሥራ ወደ ውጭ", C_ACC)], C_ACC, sz)
        self.sfx("ding", -12)
        self.play(FadeIn(good, shift=LEFT * 0.2), run_time=0.4)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ tip cards
    def beat_tip(self, c):
        sz = 36
        l1 = row_of([mini_scale(0.8), ("ሚዛኑን አስቡ", INK), lat("(X − M)", 32, color=C_BAL, weight=BOLD)], sz, buff=0.25)
        l2 = row_of([lat("import > export", 34, color=C_IMP, weight=BOLD), lat("→", 34, weight=BOLD), coin(0.8),
                     worker(0.5), ("ወደ ውጭ ይፈሳሉ", INK)], sz, buff=0.22)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        for m in content[1:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        self.until_at(c, "ሚዛኑን", 0.15)
        self.sfx("pop", -12)
        self.play(content[1].animate.set_opacity(1), run_time=0.4)
        self.until_at(c, "ገቢ ንግድ", 0.15)
        self.sfx("pop", -12)
        self.play(content[2].animate.set_opacity(1), run_time=0.4)
        self.until_at(c, "ገንዘብና", 0.15)
        self.play(Circumscribe(VGroup(l2[2], l2[3]), color=C_ACC, buff=0.08), run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok: the scale tips, the jobs leave
    def beat_tt_scale(self, c):
        cx = L["cx"]
        head = self.header([lat("imports", 44, color=C_IMP, weight=BOLD), lat(">", 44, weight=BOLD),
                            lat("exports", 44, color=C_EXP, weight=BOLD)])
        S = self.scale_stage(P(cx, 1.35), 0.9, 3, 3)
        lx = am("ወጪ (X)", 22, color=C_EXP, weight=BOLD).move_to(P(cx - S["pan_x"], 1.15))
        lm = am("ገቢ (M)", 22, color=C_IMP, weight=BOLD).move_to(P(cx + S["pan_x"], 1.15))
        xv, mv = S["xv"], S["mv"]
        rb = VGroup(lat("X − M =", 32, color=C_BAL, weight=BOLD),
                    counter(lambda: xv.get_value() - mv.get_value(), C_BAL, 42)).arrange(RIGHT, buff=0.15)
        rb.move_to(P(cx, 4.05))
        rb[1].next_to(rb[0], RIGHT, buff=0.15)
        J = self.JP
        T = self.jobs_stage(J)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(S["live"]), FadeIn(lx), FadeIn(lm), FadeIn(rb),
                  Create(T["gh"]), Create(T["ga"]), Create(T["border"]), FadeIn(T["facs"]), FadeIn(T["crews"]),
                  FadeIn(T["cty"]), FadeIn(T["lh"]), FadeIn(T["la"]), FadeIn(T["rh"]), FadeIn(T["ra"]),
                  run_time=0.45)
        self.hdr = head
        self.fly(S, 1, 4, P(cx + 3.2, 3.4), 1.1, lag=0.2, arc=0.6)
        self.until_at(c, "ሚዛኑ", 0.1)
        px = S["pan_x"]
        tip = CurvedArrow(P(cx + px + 0.95, 2.95), P(cx + px + 0.8, 1.65), angle=-PI / 3, color=C_IMP, stroke_width=6)
        self.sfx("whoosh", -12)
        self.play(Create(tip), rb.animate.set_color(C_DEBT), Circumscribe(rb, color=C_DEBT, buff=0.08),
                  run_time=0.6)
        self.until_at(c, "ፋብሪካና", 0.1)
        self.outsource(J, T, 0.9)
        self.play(Circumscribe(T["rh"], color=C_JOB, buff=0.08), run_time=self.step(c, 0.8))
        self.tail(c)

    def beat_tt_tip(self, c):
        r1 = row_of([mini_scale(0.75), lat("import > export", 34, color=C_IMP, weight=BOLD)], 34, buff=0.25)
        r2 = row_of([factory(0.45), worker(0.42), lat("→", 34, weight=BOLD), city(0.45), ("ሥራ ወደ ውጭ", INK)], 34,
                    buff=0.18)
        g = self.card("አስታውሱ", [r1, r2])
        box, content = g
        for m in content[1:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        self.until_at(c, "ገቢ ንግድ", 0.15)
        self.sfx("pop", -12)
        self.play(content[1].animate.set_opacity(1), run_time=0.4)
        self.until_at(c, "ሥራ ወደ", 0.15)
        self.sfx("pop", -12)
        self.play(content[2].animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(content[2], color=C_ACC, buff=0.08), run_time=self.step(c, 0.8))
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
        with self.cue("optAB") as c:
            self.beat_rows(c, ((0, None), (1, "ቢ፣")))
        with self.cue("optCD") as c:
            self.beat_rows(c, ((2, None), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("define") as c:
            self.clear(c.t(0.05))
            self.beat_define(c)
        with self.cue("deficit") as c:
            self.beat_deficit(c)
        with self.cue("jobs") as c:
            self.clear(c.t(0.05))
            self.beat_jobs(c)
        with self.cue("debt") as c:
            self.clear(c.t(0.05))
            self.beat_debt(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.restore_card()
            self.beat_answer(c, "C", VERDICT)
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
            self.beat_next(c, 12, "በአፍሪካ ከፍተኛው የገቢ ልዩነት የት ነው?")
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
            self.until_at(c, "የንግድ", 0.1)
            if len(self.q_ti):
                self.play(Circumscribe(self.q_ti, color=C_BAL, buff=0.06), run_time=0.45)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(0.6, min(1.4, c.left(0.75))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_scale") as c:
            self.clear(c.t(0.04))
            self.beat_tt_scale(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            _cta(self, c, 12)
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
