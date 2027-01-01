"""2017 E.C. Economics · Question 11 — "When an individual builds on their skills by acquiring more education/training,
the individual is trying to"  (answer D: signal to the employer; no key, textbook)

Job-market signalling (Spence): the job seeker knows their own ability, the employer cannot see it (hidden
information, asymmetric information from Q10). Education and training raise skills (human capital), and the degree or
certificate is what the employer CAN see: a signal, an action taken by the side that knows more to show its quality.
B (screen) is the same problem seen from the other side: screening is done by the side that knows less (the employer,
with tests and interviews), so the roles are reversed. C (externality) is the familiar word: education does give
society a positive externality, but an externality is an unintended side effect on a third party, not what the
individual is trying to do. A (free ride) fails: a free rider enjoys a benefit without paying; here the individual
pays for the education.
The pictures:
    hook: a graduate with books · an employer at a desk with a "?" bubble; two neutral tags "signal?" and
    "externality?" (neither singled out).
    q1: "education/training" boxed (teal), "trying to" underlined (the individual's aim).
    trap (C lit): "education → society = positive externality" is true, but "trying to" = the individual's aim.
    hidden: job seeker with a skill meter · frosted wall · employer with "?": the employer cannot see ability.
    human: books fly into the job seeker (a graduation cap appears); human capital chip; the skill meter rises
    with a live readout 45 → 85.
    define: knows more (5 info cards) → knows less (1): an amber signal arrow; the action is taken by the side that
    knows more.
    diploma: the diploma travels over the wall to the employer's desk, broadcast waves, "?" → tick.
    screen: two lanes: SIGNAL worker → employer (amber) and SCREEN employer → worker (indigo, reversed arrow); the
    employer's magnifier and test sheet cross to the job seeker.
    answer D, why A / B / C fail, exam tip (who took the action?), recap, next: Question 12.
Colours: job seeker sky · employer orange · signal / diploma amber · screening indigo · skill / productivity teal ·
externality / society pink · trap yellow · fails red.
The trap, hidden, human, define, diploma, screen, why, tip and recap beats appear only in the 16:9 cut.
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
from thumbnails import (EMPL, EXTC, SCRC, SIGC, SKIL, WORK, book, bubble, coin, desk, diploma, house,  # noqa: E402
                        magnifier, person, test_sheet, wall, waves)

Q = json.loads((HERE / "script.json").read_text())["question"]

C_WRK = WORK      # job seeker — sky
C_EMP = EMPL      # employer — orange
C_SIG = SIGC      # signal · diploma — amber
C_SCR = SCRC      # screening — indigo
C_SKL = SKIL      # skill · productivity — teal
C_EXT = EXTC      # externality · society — pink
C_INFO = "#94A3B8"  # information cards — slate
FPS = 1 / 30

VERDICT = {"A": False, "B": False, "C": False, "D": True}
RECAP = ["አሠሪው ችሎታን አያይም", "ትምህርት = signal", "መልሱ D"]
# per-phrase kit beats: lock their steps to the narrator's words (markers) or to phrase onsets (indices)
MARKS = {"recap": ("አሠሪው", "ትምህርት", "መልሱ"), "outro": ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም")}
ONSET_IDX = {"why": (0, 2, 4)}    # ወጪውን… · ማጣራት… · ውጫዊ…

_vs.SUB_COLOURS += [(r"\b[Ss]ignal(ing)?\b", C_SIG), (r"\b[Ss]creen(ing)?\b", C_SCR),
                    (r"(positive )?externality", C_EXT), (r"productivity|human capital", C_SKL)]

if PORTRAIT:
    H = dict(title=(L["cx"], 4.4), tsz=54, g=0.3, wx=-2.45, ex=1.9, ps=1.22, bub=(1.6, 1.15), qsz=70, lsz=24,
             tags=((L["cx"], -0.6), (L["cx"], -1.65)), tagsz=30)
    OFF = dict(g=0.0, wx=-2.3, mx=-3.25, mh=2.2, lx=-0.75, wh=2.8, ex=1.95, ps=1.2, bub=(1.45, 3.15),
               bw=(1.7, 1.2), lsz=22, qsz=64, dw=0.75, title=(L["cx"], 4.7))
else:
    H = dict(title=(0.0, 2.95), tsz=66, g=-1.75, wx=-4.6, ex=4.6, ps=1.35, bub=(1.9, 1.3), qsz=84, lsz=28,
             tags=((-0.7, 1.55), (-0.7, 0.45)), tagsz=34)
    OFF = dict(g=-1.75, wx=-4.7, mx=-6.15, mh=2.35, lx=-0.4, wh=3.0, ex=4.6, ps=1.35, bub=(3.2, 1.3),
               bw=(2.0, 1.3), lsz=26, qsz=76, dw=0.95, title=(-3.9, 3.25))


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(s):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in s)


def txt(s, size, color=INK, weight=BOLD):
    return (am if is_am(s) else lat)(s, size, color=color, weight=weight)


def pill(parts, color, size=26, fill=BG, ink=None):
    items = [p if isinstance(p, Mobject) else txt(p, size, ink or color) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=0.15)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.4, height=t.height + 0.28, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def neutral_tag(parts, size):
    return pill(parts, INK, size, fill=C_CARD, ink=INK)


def label2(a, e, color, sa=26, se=18):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=DIM)).arrange(RIGHT, buff=0.12)


def info_card(s=1.0):
    box = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.32, fill_color=C_INFO, fill_opacity=1,
                           stroke_color=BG, stroke_width=2)
    i = lat("i", 20, color=BG, weight=BOLD).move_to(box)
    return VGroup(box, i).scale(s)


def tick_disc(color=C_SIG, r=0.36):
    return VGroup(Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=3),
                  VMobject(stroke_color=BG, stroke_width=9).set_points_as_corners(
                      [[-0.16 * r / 0.36, 0.0, 0], [-0.04 * r / 0.36, -0.13 * r / 0.36, 0],
                       [0.18 * r / 0.36, 0.15 * r / 0.36, 0]]))


def lane(word, color, reverse, size=26, icon=0.42, alen=2.2, note=None):
    """who acts on whom: [WORD] job seeker —→ employer (reverse=True: the arrow points back at the job seeker)."""
    wk = person(icon, C_WRK, "grad")
    em = person(icon, C_EMP, "boss")
    a, b = (RIGHT * alen, ORIGIN) if reverse else (ORIGIN, RIGHT * alen)
    arr = Arrow(a, b, buff=0, color=color, stroke_width=8, max_tip_length_to_length_ratio=0.18)
    row = VGroup(wk, arr, em).arrange(RIGHT, buff=0.18)
    arr.set_y(wk.get_y())
    tag = pill([lat(word, size, color=color, weight=BOLD)], color, size)
    g = VGroup(tag, row)
    if note is not None:
        g.add(note)
    g.arrange(RIGHT, buff=0.3)
    g.tag, g.arr, g.wk, g.em = tag, arr, wk, em
    return g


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


def counter(tracker, color, size):
    """a live whole number whose digits keep their z-index after every rebuild."""
    num = DecimalNumber(tracker.get_value(), num_decimal_places=0, font_size=size, color=color)

    def upd(m):
        m.set_value(tracker.get_value())
        for sub in m.get_family():
            sub.set_z_index(20)
    num.add_updater(upd)
    return num


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q11"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing: onsets relative to the file's floor
    def _ons(self, cid):
        cache = self.__dict__.setdefault("_ons_cache", {})
        if cid not in cache:
            info = self.durs.get(cid)
            p = self.EPISODE / "audio" / info["file"] if info else None
            cache[cid] = phrase_onsets(p) if p is not None and p.exists() else ([], None)
        return cache[cid]

    @contextmanager
    def cue(self, cid, subtitle=True):
        with super().cue(cid, subtitle) as c:
            o, _ = self._ons(cid)
            if cid in ("pause", "tt_pause"):      # the 3-2-1 steps on the last three phrase onsets
                if len(o) >= 3:
                    c.onsets = o[-3:]
            elif cid in MARKS:
                c.onsets = [self.at(c, m, 0.0) for m in MARKS[cid]]
            elif cid in ONSET_IDX:
                c.onsets = [self.on(c, k, 0.0) for k in ONSET_IDX[cid]]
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

    def on(self, c, k, early=0.08):
        """seconds into cue c of its k-th phrase onset (where the text share lands between two onsets)."""
        ons, _ = self._ons(c.id)
        if k < len(ons):
            return max(0.0, ons[k] - early)
        return max(0.0, c.dur * (k + 1) / (k + 3) - early)

    def tail(self, c, frac=0.5):
        self.wait(max(FPS, c.left(frac)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def until_on(self, c, k, lead=0.0):
        c.until(self.on(c, k) - lead)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        title = VGroup(am("ተጨማሪ ትምህርት", H["tsz"], color=INK, weight=BOLD),
                       lat("· more education", H["tsz"] - 24, color=DIM))
        title.arrange(DOWN if PORTRAIT else RIGHT, buff=0.12 if PORTRAIT else 0.3)
        fit(title)
        title.move_to(P(*H["title"]))
        g = H["g"]
        x0, x1 = (L["cx"] - L["max_w"] / 2, L["cx"] + L["max_w"] / 2) if PORTRAIT else (-6.8, 6.8)
        ground = Line(P(x0, g), P(x1, g), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        wk = person(H["ps"], C_WRK, "grad").move_to(P(H["wx"], g), aligned_edge=DOWN)
        bk = VGroup(*[book(0.55 * H["ps"], col) for col in ("#A78BFA", "#60A5FA", "#F472B6")]).arrange(UP, buff=0.03)
        bk.next_to(wk, RIGHT, buff=0.12).align_to(wk, DOWN)
        dk = desk(1.35 * H["ps"], 0.5 * H["ps"]).move_to(P(H["ex"], g), aligned_edge=DOWN)
        em = person(H["ps"] * 0.92, C_EMP, "boss").move_to(P(H["ex"], g + 0.25 * H["ps"]), aligned_edge=DOWN)
        labs = VGroup(label2("ሥራ ፈላጊ", "job seeker", C_WRK, H["lsz"], H["lsz"] - 8).next_to(P(H["wx"], g), DOWN, 0.16),
                      label2("አሠሪ", "employer", C_EMP, H["lsz"], H["lsz"] - 8).next_to(P(H["ex"], g), DOWN, 0.16))
        self.sfx("whoosh", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), Create(ground), FadeIn(wk, shift=UP * 0.2),
                  LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in bk], lag_ratio=0.3), FadeIn(labs[0]),
                  run_time=c.t(0.12))
        self.until_at(c, "ለአሠሪው")
        self.sfx("pop", -10)
        self.play(FadeIn(em, shift=UP * 0.2), FadeIn(dk, shift=UP * 0.2), FadeIn(labs[1]), run_time=0.4)
        bw, bh = H["bub"]
        bb = bubble(bw, bh, tail=DR).move_to(em.get_top() + UP * (bh / 2 + 0.25) + LEFT * (0.55 if PORTRAIT else 0.7))
        q = lat("?", H["qsz"], color=C_ACC, weight=BOLD).move_to(bb.main)
        self.play(FadeIn(bb, scale=0.6), run_time=0.3)
        self.play(FadeIn(q, scale=1.5), run_time=0.25)
        self.until_at(c, "ምልክት")
        t1 = neutral_tag([am("ምልክት", H["tagsz"], weight=BOLD), lat("· signal?", H["tagsz"] - 4, weight=BOLD)],
                         H["tagsz"])
        t2 = neutral_tag([am("ውጫዊ ተጽዕኖ", H["tagsz"], weight=BOLD),
                          lat("· externality?", H["tagsz"] - 4, weight=BOLD)], H["tagsz"])
        t1.move_to(P(*H["tags"][0]))
        t2.move_to(P(*H["tags"][1]))
        self.sfx("pop", -12)
        self.play(FadeIn(t1, shift=UP * 0.2), run_time=0.4)
        self.until_at(c, "ወይስ")
        self.sfx("pop", -12)
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.4)
        self.play(Wiggle(q, scale_value=1.3), run_time=max(FPS, min(0.9, c.left(0.7))))
        self.hook = VGroup(title, ground, wk, bk, dk, em, labs, bb, q, t1, t2)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("education/training",))
        for g in self.q_hl:
            g.set_color(C_SKL)
        self.q_try = VGroup()
        for line in self.q_stem:
            g = find_word(line, "trying to")
            if g is not None:
                self.q_try = g
                break
        if not len(self.q_try):
            for line in self.q_stem:
                g = find_word(line, "trying")
                if g is not None:
                    self.q_try = g
                    break

    def try_line(self):
        t = self.q_try
        return Line(t.get_corner(DL) + DOWN * 0.07, t.get_corner(DR) + DOWN * 0.07, color=C_ACC, stroke_width=5)

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.3))
        self.until_at(c, "ትምህርትና", 0.1)
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        box = SurroundingRectangle(grp, color=C_SKL, buff=0.08, corner_radius=0.08)
        self.sfx("pop", -12)
        self.play(Create(box), run_time=0.4)
        self.until_at(c, "እየሞከረ", 0.1)
        ul = self.try_line()
        self.sfx("pop", -12)
        self.play(Create(ul), self.q_try.animate.set_color(C_ACC), run_time=0.4)
        self.play(Wiggle(box), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.q_box, self.q_ul = box, ul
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
        self.tail(c, 0.7)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)

    CARD_K = 0.8

    def restore_card(self):
        """undo the trap's shrink (beat_answer only re-positions the card)."""
        if getattr(self, "q_shrunk", False):
            self.qcard.scale(1 / self.CARD_K, about_edge=UP)
            self.q_shrunk = False
        self.q_try.set_color(INK)
        if hasattr(self, "q_ext"):
            self.q_ext.set_color(INK)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)
            r[1].set_color(C_ACCENT)
            r[2].set_color(INK)

    # ------------------------------------------------------------------ trap: externality is true for society (YouTube)
    def beat_trap(self, c):
        C = self.opts[2]
        k = self.CARD_K
        self.sfx("pop", -12)
        self.q_shrunk = True
        self.play(VGroup(self.qcard, self.q_ul).animate.scale(k, about_edge=UP), run_time=0.35)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), C[1].animate.set_color(C_ACC), run_time=0.3)
        self.until_at(c, "ሲ ነው")
        ext = self.phrase(C, "externality")
        self.q_ext = ext
        if not len(ext):
            ext = C[2]
        ul = Line(ext.get_corner(DL) + DOWN * 0.06, ext.get_corner(DR) + DOWN * 0.06, color=C_EXT, stroke_width=5)
        self.sfx("pop", -10)
        self.play(Create(ul), ext.animate.set_color(C_EXT), run_time=0.4)
        sz = 26
        y = self.qcard.get_bottom()[1] - 0.45
        self.until_on(c, 2)      # ትምህርት ለኅብረተሰቡ…
        hs = VGroup(*[house(0.42) for _ in range(3)]).arrange(RIGHT, buff=0.06)
        p1 = pill([lat("education", sz, color=C_SKL, weight=BOLD), lat("→", sz + 4, weight=BOLD), hs,
                   am("ኅብረተሰብ", sz, color=C_EXT, weight=BOLD), lat("= positive externality", sz, color=C_EXT,
                                                                  weight=BOLD),
                   am("(እውነት)", sz - 4, color=INK)], C_EXT, sz)
        p1.scale_to_fit_height(min(p1.height, 0.62))
        fit(p1, L["max_w"])
        p1.move_to(P(L["cx"], y))
        self.sfx("whoosh", -12)
        self.play(FadeIn(p1, shift=UP * 0.15), run_time=0.5)
        self.until_at(c, "ጥያቄው")
        p2 = pill([lat("trying to", sz, color=C_ACC, weight=BOLD), lat("=", sz + 4, weight=BOLD),
                   am("የግለሰቡ ዓላማ", sz, color=C_ACC, weight=BOLD), lat("· the individual's aim", sz - 4, color=DIM)],
                  C_ACC, sz)
        p2.scale_to_fit_height(p1.height).move_to(p1)
        self.sfx("boing", -12)
        self.play(FadeOut(p1), FadeIn(p2, scale=1.1), Circumscribe(self.q_try, color=C_ACC, buff=0.06), run_time=0.5)
        self.play(Wiggle(p2[1][0], scale_value=1.15), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the office: job seeker · wall · employer
    def office(self, lay, skill=50, cap=True, with_wall=True):
        g = lay["g"]
        x0, x1 = (L["cx"] - L["max_w"] / 2, L["cx"] + L["max_w"] / 2) if PORTRAIT else (-6.8, 6.8)
        ground = Line(P(x0, g), P(x1, g), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        wk = person(lay["ps"], C_WRK, "grad").move_to(P(lay["wx"], g), aligned_edge=DOWN)
        if not cap:
            for part in wk[2:]:
                part.set_opacity(0)
        dk = desk(1.35 * lay["ps"], 0.5 * lay["ps"]).move_to(P(lay["ex"], g), aligned_edge=DOWN).set_z_index(2)
        em = person(lay["ps"] * 0.92, C_EMP, "boss").move_to(P(lay["ex"], g + 0.25 * lay["ps"]), aligned_edge=DOWN)
        wl = wall(0.55 if not PORTRAIT else 0.42, lay["wh"]).move_to(P(lay["lx"], g + lay["wh"] / 2)).set_z_index(3)
        labs = VGroup(label2("ሥራ ፈላጊ", "job seeker", C_WRK, lay["lsz"], lay["lsz"] - 8).next_to(P(lay["wx"], g), DOWN, 0.16),
                      label2("አሠሪ", "employer", C_EMP, lay["lsz"], lay["lsz"] - 8).next_to(P(lay["ex"], g), DOWN, 0.16))
        # the worker's real ability: a skill meter only the worker's side of the wall can see
        self.skill = ValueTracker(skill)
        mh, mx = lay["mh"], lay["mx"]
        w_out = 0.42 if not PORTRAIT else 0.34
        frame = RoundedRectangle(corner_radius=0.06, width=w_out, height=mh, stroke_color=INK, stroke_width=3,
                                 fill_color=C_PANEL, fill_opacity=1).move_to(P(mx, g + mh / 2))
        fill = always_redraw(lambda: Rectangle(width=w_out - 0.1, height=max(0.01, (mh - 0.1) * self.skill.get_value() / 100),
                                               fill_color=C_SKL, fill_opacity=1, stroke_width=0
                                               ).move_to(P(mx, g + 0.05), aligned_edge=DOWN))
        num = counter(self.skill, C_SKL, 34 if not PORTRAIT else 28)
        num.next_to(frame, UP, buff=0.1)
        mlab = am("ችሎታ", 24 if not PORTRAIT else 20, color=C_SKL, weight=BOLD).next_to(num, UP, buff=0.06)
        meter = VGroup(frame, fill, num, mlab)
        bw, bh = lay["bw"]
        bb = bubble(bw, bh, tail=DR).move_to(P(*lay["bub"]))
        q = lat("?", lay["qsz"], color=C_ACC, weight=BOLD).move_to(bb.main)
        return dict(ground=ground, wk=wk, dk=dk, em=em, wall=wl, labs=labs, meter=meter, bb=bb, q=q)

    # ------------------------------------------------------------------ hidden: the employer cannot see ability (YouTube)
    def beat_hidden(self, c):
        O = self.office(OFF, skill=50, cap=False)
        self.O = O
        title = pill([am("የሥራ ገበያ", 30, color=INK, weight=BOLD), lat("· job market", 22, color=DIM)], INK, 30)
        title.move_to(P(*OFF["title"]))
        self.sfx("whoosh", -10)
        self.play(Create(O["ground"]), FadeIn(O["wk"], shift=UP * 0.2), FadeIn(O["em"], shift=UP * 0.2),
                  FadeIn(O["dk"], shift=UP * 0.2), FadeIn(O["labs"]), FadeIn(title, shift=DOWN * 0.2),
                  run_time=c.t(0.1))
        self.until_at(c, "የሥራ")
        self.sfx("pop", -12)
        self.play(FadeIn(O["meter"][0]), FadeIn(O["meter"][1]), FadeIn(O["meter"][2]), FadeIn(O["meter"][3]),
                  run_time=0.5)
        k1 = am("ያውቃል", 26, color=C_WRK, weight=BOLD).next_to(O["wk"], UP, buff=0.15)
        self.play(FadeIn(k1, shift=LEFT * 0.1), run_time=0.3)
        self.until_at(c, "ማየት", 0.5)
        wl = O["wall"]
        wl.shift(UP * 6)
        self.add(wl)
        self.sfx("whoosh", -10)
        self.play(wl.animate.shift(DOWN * 6), run_time=0.55, rate_func=rate_functions.ease_out_cubic)
        self.sfx("pop", -10)
        self.play(FadeIn(O["bb"], scale=0.6), run_time=0.3)
        k2 = am("አያይም", 24, color=C_EMP, weight=BOLD).next_to(O["bb"].main, DOWN, buff=0.08)
        k2.set_x(O["bb"].main.get_x() - 0.1)
        self.play(FadeIn(O["q"], scale=1.5), FadeIn(k2), run_time=0.35)
        self.play(Wiggle(O["q"], scale_value=1.3), run_time=0.6)
        self.until_at(c, "ያልተመጣጠነ")
        asy = pill([lat("asymmetric information", 26, color="#E879F9", weight=BOLD),
                    am("· ጥያቄ 10", 22, color=DIM)], "#E879F9", 26)
        asy.move_to(P(3.2, 3.25))
        self.sfx("ding", -10)
        self.play(FadeIn(asy, shift=DOWN * 0.2), run_time=0.45)
        self.play(Circumscribe(asy, color="#E879F9", buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.hidden_extra = VGroup(title, k1, k2, asy)
        self.tail(c)

    # ------------------------------------------------------------------ human capital: skills really grow (YouTube)
    def beat_human(self, c):
        O = self.O
        title, k1, k2, asy = self.hidden_extra
        bk = VGroup(*[book(0.75, col) for col in ("#A78BFA", "#60A5FA", "#F472B6")]).arrange(UP, buff=0.04)
        tools = VGroup(bk, am("ትምህርት · ሥልጠና", 24, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.2)
        tools.move_to(P(-4.0, 2.1))
        self.sfx("whoosh", -12)
        self.play(FadeOut(asy), FadeOut(k1), LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in bk], lag_ratio=0.3),
                  FadeIn(tools[1]), run_time=c.t(0.12))
        self.until_at(c, "በሰው")
        wk = O["wk"]
        self.sfx("pop", -10)
        self.play(LaggedStart(*[b.animate.move_to(wk[1].get_center()).scale(0.2).set_opacity(0) for b in bk],
                              lag_ratio=0.25), FadeOut(tools[1]), run_time=0.9)
        self.remove(bk)
        self.play(*[p.animate.set_opacity(1) for p in wk[2:]], Flash(wk[1], color=C_SIG, line_length=0.2,
                                                                       flash_radius=0.5), run_time=0.45)
        self.until_at(c, "ኢንቨስትመንት")
        hc = pill([lat("human capital", 28, color=C_SKL, weight=BOLD), lat("=", 28, weight=BOLD),
                   am("በሰው ኃይል ላይ ኢንቨስትመንት", 26, color=INK, weight=BOLD), coin(0.9)], C_SKL, 28)
        fit(hc, 8.6)
        hc.move_to(P(-2.3, 3.25))
        self.sfx("ding", -10)
        self.play(FadeOut(title), FadeIn(hc, shift=DOWN * 0.2), run_time=0.45)
        self.until_at(c, "ክህሎትንና")
        up = Arrow(DOWN * 0.45, UP * 0.45, buff=0, color=C_SKL, stroke_width=8)
        up.next_to(O["meter"][0], RIGHT, buff=0.12).shift(UP * 0.3)
        plab = VGroup(am("ክህሎት ↑", 22, color=C_SKL, weight=BOLD), lat("· productivity", 18, color=DIM)
                      ).arrange(RIGHT, buff=0.08).next_to(O["meter"], UP, buff=0.12)
        plab.align_to(O["meter"][0], LEFT).shift(LEFT * 0.15)
        self.sfx("whoosh", -12)
        self.play(self.skill.animate.set_value(85), GrowArrow(up), FadeIn(plab), run_time=1.3,
                  rate_func=rate_functions.ease_in_out_sine)
        self.play(Wiggle(O["q"], scale_value=1.2), Circumscribe(O["meter"][0], color=C_SKL, buff=0.06),
                  run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ define: signalling (YouTube)
    def beat_define(self, c):
        g, xs, xe = -1.2, -4.9, 4.9
        wk = person(1.2, C_WRK, "grad").move_to(P(xs, g), aligned_edge=DOWN)
        em = person(1.2, C_EMP, "boss").move_to(P(xe, g), aligned_edge=DOWN)
        head = pill([lat("Signaling", 34, color=C_SIG, weight=BOLD), am("ምንድን ነው?", 30, color=INK, weight=BOLD)],
                    C_SIG, 34).move_to(P(0, 3.2))
        self.sfx("whoosh", -10)
        self.play(FadeIn(wk, shift=UP * 0.2), FadeIn(em, shift=UP * 0.2), FadeIn(head, shift=DOWN * 0.2),
                  run_time=c.t(0.08))
        self.until_at(c, "ብዙ")
        sw = VGroup(*[info_card(1.1) for _ in range(5)]).arrange(UP, buff=0.05).next_to(wk, RIGHT, buff=0.25
                                                                                          ).align_to(wk, DOWN)
        se = VGroup(info_card(1.1)).next_to(em, LEFT, buff=0.25).align_to(em, DOWN)
        lw = VGroup(am("ብዙ መረጃ ያለው", 28, color=C_WRK, weight=BOLD), lat("knows more", 20, color=DIM)
                    ).arrange(DOWN, buff=0.06).next_to(VGroup(wk, sw), DOWN, buff=0.2)
        le = VGroup(am("መረጃ የጎደለው", 28, color=C_EMP, weight=BOLD), lat("knows less", 20, color=DIM)
                    ).arrange(DOWN, buff=0.06).next_to(VGroup(em, se), DOWN, buff=0.2)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in sw], lag_ratio=0.25), FadeIn(lw), run_time=0.9)
        self.play(FadeIn(se[0], shift=DOWN * 0.3), FadeIn(le), run_time=0.4)
        self.until_at(c, "ጥራቱን")
        y = g + 1.0
        arr = Arrow(P(-3.0, y), P(3.0, y), buff=0, color=C_SIG, stroke_width=10, max_tip_length_to_length_ratio=0.08)
        wv = waves(0.9, C_SIG).move_to(P(-2.55, y)).shift(RIGHT * 0.25)
        al = VGroup(am("ጥራቱን ያሳያል", 30, color=C_SIG, weight=BOLD), lat("· shows its quality", 22, color=DIM)
                    ).arrange(RIGHT, buff=0.12).next_to(arr, UP, buff=0.25)
        self.sfx("whoosh", -10)
        self.play(GrowArrow(arr), FadeIn(al, shift=UP * 0.1), run_time=0.6)
        self.play(LaggedStart(*[Create(a) for a in wv], lag_ratio=0.3), run_time=0.5)
        self.until_at(c, "እርምጃ")
        dfn = pill([lat("signal", 30, color=C_SIG, weight=BOLD), lat("=", 30, weight=BOLD),
                    am("ብዙ የሚያውቀው ወገን የሚወስደው እርምጃ", 30, color=INK, weight=BOLD)], C_SIG, 30)
        fit(dfn, 11.6)
        dfn.move_to(head)
        who = pill([am("እርምጃውን የወሰደው፦", 24, color=INK, weight=BOLD), am("ሥራ ፈላጊው", 24, color=C_WRK, weight=BOLD)],
                   C_WRK, 24).next_to(arr, DOWN, buff=0.3)
        self.sfx("ding", -10)
        self.play(FadeOut(head), FadeIn(dfn, shift=DOWN * 0.2), run_time=0.45)
        self.play(FadeIn(who, shift=UP * 0.1), Indicate(wk, color=C_SIG, scale_factor=1.05), run_time=0.5)
        self.play(Circumscribe(dfn, color=C_SIG, buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the diploma crosses the wall (both cuts)
    def beat_diploma(self, c, tiktok=False):
        lay = OFF
        O = self.office(lay, skill=85, cap=True)
        self.O = O
        parts = [O["ground"], O["wk"], O["em"], O["dk"], O["labs"], O["meter"], O["wall"], O["bb"], O["q"]]
        title = None
        if tiktok:
            title = VGroup(am("አሠሪው ችሎታን አያይም", 36, color=INK, weight=BOLD),
                           lat("the employer can't see ability", 20, color=DIM)).arrange(DOWN, buff=0.1)
            fit(title)
            title.move_to(P(*lay["title"]))
            parts.append(title)
        self.sfx("whoosh", -10)
        self.play(*[FadeIn(p) for p in parts], run_time=c.t(0.08))
        wk, em = O["wk"], O["em"]
        dp = diploma(lay["dw"]).rotate(0.1)
        dp.move_to(wk.get_right() + RIGHT * (0.45 * lay["dw"]) + UP * 0.35 * lay["ps"]).set_z_index(6)
        if tiktok:
            self.until_at(c, "ዲግሪያችሁ", 0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(dp, scale=0.6), run_time=0.35)
        dl = VGroup(am("ዲግሪ · ሰርተፊኬት", 22 if PORTRAIT else 26, color=C_SIG, weight=BOLD)
                    ).next_to(dp, UP, buff=0.12)
        if not tiktok:
            self.play(FadeIn(dl, shift=UP * 0.1), run_time=0.3)
            self.until_at(c, "አሠሪው")
        target = O["dk"].get_top() + UP * (0.24 * lay["dw"]) + LEFT * (0.42 * lay["ps"])
        peak = O["wall"].get_top()[1] + (0.45 if PORTRAIT else 0.55)
        path = VMobject().set_points_smoothly([dp.get_center(), P(lay["lx"] - 0.6, peak), P(lay["lx"] + 0.6, peak),
                                               target])
        self.sfx("whoosh", -10)
        anims = [MoveAlongPath(dp, path, rate_func=rate_functions.ease_in_out_sine)]
        if not tiktok:
            anims.append(FadeOut(dl))
        self.play(*anims, run_time=1.0)
        self.play(dp.animate.scale(0.8), run_time=0.2)
        if not tiktok:
            obs = VGroup(am("አሠሪው የሚያየው", 24, color=C_SIG, weight=BOLD), lat("observable", 18, color=DIM)
                         ).arrange(DOWN, buff=0.04).next_to(O["dk"], LEFT, buff=0.35).align_to(O["dk"], DOWN)
            self.play(FadeIn(obs, shift=LEFT * 0.1), run_time=0.35)
            self.until_at(c, "ምልክት")
        else:
            self.until_at(c, "ምልክት", 0.1)
        wv = waves(0.7 if PORTRAIT else 0.9, C_SIG, direction=UL)
        wv.move_to(dp.get_corner(UL) + UL * (0.3 if PORTRAIT else 0.4))
        stag = pill([am("ምልክት", 26 if PORTRAIT else 30, color=C_SIG, weight=BOLD),
                     lat("· signal", 22 if PORTRAIT else 26, color=C_SIG, weight=BOLD)], C_SIG,
                    26 if PORTRAIT else 30)
        if PORTRAIT:
            stag.move_to(P(L["cx"], lay["g"] - 1.1))
        else:
            stag.move_to(P(0.9, 3.25))
        self.sfx("ding", -10)
        self.play(LaggedStart(*[Create(a) for a in wv], lag_ratio=0.25), FadeIn(stag, shift=DOWN * 0.15),
                  Flash(dp.seal, color=C_SIG, line_length=0.18, flash_radius=0.3), run_time=0.6)
        if not tiktok:
            self.until_on(c, 5)       # ችሎታ አለኝ…
        say = pill([am("ችሎታ አለኝ!", 22 if PORTRAIT else 26, color=C_SIG, weight=BOLD)], C_SIG, 22 if PORTRAIT else 26)
        if PORTRAIT:
            say.next_to(stag, DOWN, buff=0.25)
        else:
            say.next_to(wv, UL, buff=0.1)
        tk = tick_disc(C_SIG, 0.36 if not PORTRAIT else 0.3).move_to(O["q"])
        self.sfx("pop", -10)
        self.play(FadeIn(say, scale=1.1), FadeOut(O["q"], scale=0.5), FadeIn(tk, scale=0.5), run_time=0.45)
        self.play(Flash(tk, color=C_SIG, line_length=0.22, flash_radius=0.5), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.dip = dict(dp=dp, wv=wv, stag=stag, say=say, tk=tk, obs=None if tiktok else obs)
        self.tail(c)

    # ------------------------------------------------------------------ screen: the roles reversed (YouTube)
    def beat_screen(self, c):
        O, D = self.O, self.dip
        sig = lane("SIGNAL", C_SIG, False, 24, 0.36, 2.0, am("ሥራ ፈላጊው ያሳያል", 24, color=C_SIG, weight=BOLD))
        scr = lane("SCREEN", C_SCR, True, 24, 0.36, 2.0, am("አሠሪው ያጣራል", 24, color=C_SCR, weight=BOLD))
        lanes = VGroup(sig, scr).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P(0.6, 2.95))
        self.sfx("whoosh", -12)
        self.play(FadeOut(D["stag"]), FadeOut(D["say"]), FadeOut(D["wv"]), FadeIn(sig, shift=DOWN * 0.15),
                  run_time=c.t(0.08))
        self.until_at(c, "ተቃራኒው", 0.1)
        self.sfx("boing", -12)
        self.play(FadeIn(scr, shift=DOWN * 0.15), run_time=0.5)
        self.play(Wiggle(scr.arr, scale_value=1.15), run_time=0.5)
        self.until_at(c, "መረጃ")
        kl = VGroup(am("መረጃ የጎደለው", 24, color=C_EMP, weight=BOLD), lat("knows less", 18, color=DIM)
                    ).arrange(DOWN, buff=0.04)
        kl.move_to(D["obs"])
        self.play(FadeOut(D["obs"]), FadeIn(kl), Circumscribe(O["em"], color=C_SCR, buff=0.1), run_time=0.6)
        self.until_at(c, "በፈተናና")
        mg = magnifier(1.0).move_to(O["em"].get_left() + LEFT * 0.35 + UP * 0.9).set_z_index(7)
        ts = test_sheet(0.8).set_z_index(6).move_to(O["dk"].get_top() + UP * 0.45 + RIGHT * 0.5)
        iv = VGroup(am("ፈተና", 22, color=C_SCR, weight=BOLD), am("· ቃለ መጠይቅ", 22, color=C_SCR, weight=BOLD)
                    ).arrange(RIGHT, buff=0.08)
        self.sfx("pop", -10)
        self.play(FadeIn(mg, scale=0.6), FadeIn(ts, scale=0.6), FadeOut(D["tk"]), FadeIn(O["q"]), run_time=0.45)
        wk = O["wk"]
        peak = O["wall"].get_top()[1] + 0.55
        p1 = VMobject().set_points_smoothly([mg.get_center(), P(OFF["lx"] + 0.6, peak), P(OFF["lx"] - 0.6, peak),
                                             wk[1].get_center() + RIGHT * 0.15])
        p2 = VMobject().set_points_smoothly([ts.get_center(), P(OFF["lx"] + 0.5, peak - 0.3),
                                             P(OFF["lx"] - 0.5, peak - 0.3), wk.get_right() + RIGHT * 0.5 + UP * 0.2])
        iv.next_to(wk, UP, buff=0.55).shift(RIGHT * 0.9)
        self.sfx("whoosh", -10)
        self.play(MoveAlongPath(mg, p1), MoveAlongPath(ts, p2), run_time=1.0, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(iv, shift=UP * 0.1), run_time=0.3)
        self.until_at(c, "ያጣራል")
        self.sfx("ding", -12)
        self.play(Circumscribe(scr, color=C_SCR, buff=0.08), Indicate(scr.arr, color=C_SCR, scale_factor=1.0),
                  Wiggle(mg, scale_value=1.1), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal (YouTube)
    def beat_why(self, c):
        self.beat_why_wrong(c, {"A": [coin(0.8), am("ወጪውን ራሱ ይከፍላል", 20, color=INK, weight=BOLD)],
                                "B": [lat("screen", 22, color=C_SCR, weight=BOLD), lat("=", 22, weight=BOLD),
                                      am("የአሠሪው ሥራ", 20, color=INK, weight=BOLD)],
                                "C": [lat("externality", 22, color=C_EXT, weight=BOLD), lat("=", 22, weight=BOLD),
                                      am("ያልታሰበ ውጤት", 20, color=INK, weight=BOLD)]})
        self.tail(c, 0.3)

    def beat_tip(self, c):
        f = 40
        l1 = VGroup(am("እርምጃውን ማን ወሰደ?", f + 4, weight=BOLD), lat("(who acts?)", f - 14, color=DIM)
                    ).arrange(RIGHT, buff=0.2)
        l2 = lane("signal", C_SIG, False, f - 8, 0.5, 2.0, am("የሚያውቀው ያሳያል", f, color=INK, weight=BOLD))
        l3 = lane("screen", C_SCR, True, f - 8, 0.5, 2.0, am("የማያውቀው ያጣራል", f, color=INK, weight=BOLD))
        lanes = VGroup(l2, l3).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        g = self.card("የፈተና ምክር", [l1, lanes])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.08))
        for k, b in ((1, l1), (3, l2), (4, l3)):
            self.until_on(c, k, 0.1)
            self.sfx("pop", -12)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(l1, color=C_ACC, buff=0.08), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok
    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        r1 = VGroup(lane("signal", C_SIG, False, 24, 0.34, 1.3), am("የሚያውቀው ያሳያል", 34, weight=BOLD)
                    ).arrange(DOWN, buff=0.2)
        r2 = VGroup(lane("screen", C_SCR, True, 24, 0.34, 1.3), am("የማያውቀው ያጣራል", 34, weight=BOLD)
                    ).arrange(DOWN, buff=0.2)
        content = VGroup(head, r1, r2).arrange(DOWN, buff=0.5)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.3)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.until_on(c, 1, 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.4)
        self.until_on(c, 2, 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(r1, color=C_ACC), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c)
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
            self.drop(self.q_box, rt=0.2)
            self.beat_trap(c)
        with self.cue("hidden") as c:
            self.clear(c.t(0.05))
            self.beat_hidden(c)
        with self.cue("human") as c:
            self.beat_human(c)
        with self.cue("define") as c:
            self.clear(c.t(0.05))
            self.beat_define(c)
        with self.cue("diploma") as c:
            self.clear(c.t(0.05))
            self.beat_diploma(c)
        with self.cue("screen") as c:
            self.beat_screen(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.restore_card()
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
            self.beat_next(c, 12, "የሸማቾች ጥበቃ ለምን ያስፈልጋል?")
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
            self.until_at(c, "ትምህርት", 0.1)
            box = SurroundingRectangle(self.q_hl if len(self.q_hl) else self.q_stem, color=C_SKL, buff=0.08,
                                       corner_radius=0.08)
            self.play(Create(box), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(0.6, min(1.4, c.left(0.75))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_signal") as c:
            self.clear(c.t(0.04))
            self.beat_diploma(c, tiktok=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 12", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
