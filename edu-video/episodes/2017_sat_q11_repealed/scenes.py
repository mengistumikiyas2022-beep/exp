"""2017 E.C. SAT · Question 11 — the word closest in meaning to REPEALED in "The government has just repealed the law
segregating public facilities so that there will be no longer discrimination"  (answer B, cancelled).

The first SAT item with a full sentence as the stem: the kit wraps it; REPEALED is coloured fuchsia in the stem and a
"SYNONYM ≈ ?" chip joins the badge row (the paper's direction line is lost; see question.md). What it shows:
  * HOOK: a law sheet + "REPEALED" with two neutral tags cancelled? / renewed?. Hook 2: both are options; one ENDS
    the law (✗), one RENEWS it (↻): dashed lines cross from both tags to both pills (nothing decided); then the clue
    strip "… so that there will be no longer discrimination" under a magnifier.
  * TRAP: D renewed lit in yellow; the RE- of both words flashes yellow: RE·pealed = RE·newed? → ↔ opposite meanings.
  * SPLIT: REPEALED breaks into RE (sky: back, a U-turn arrow; return · recall) + PEAL (amber: call, a shout bubble;
    appeal) + -ED (dim: past).
  * MEANING: RE + PEAL = REPEAL = call back: the law sheet is called back off the public notice board to the
    government building and stamped REPEALED; = officially revoke · cancel a law.
  * CLUE: the purpose clause in teal; two facility doors for two groups with a wall between them, held up by the
    segregation law; the law is stamped out, the wall drops, one door for everyone.
  * LAW CYCLE (live "in force" meter + lamp): signed (pen) fills it, approved (stamp) and renewed (↻) keep it full;
    REPEALED drains it to zero and the lamp goes out.
  * WHY NOT: A pen — puts it in force · C stamp — approves it · D ↻ — renews it: all three keep the law alive.
Colours: REPEALED fuchsia · RE / back sky · PEAL / call amber · the purpose clause teal · signed blue ·
approved lavender · renewed orange · trap yellow · fails red · fits green (after the reveal only).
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
from thumbnails import (back_icon, call_icon, door, law_doc, pen_icon, person, renew_icon,  # noqa: E402
                        stamp_icon)

Q = json.loads((HERE / "script.json").read_text())["question"]
FPS = 1 / 30
C_WORD = "#E879F9"     # REPEALED — fuchsia (the kit's colour for the tested word)
C_RE = "#38BDF8"       # RE = back — sky
C_PEAL = "#FBBF24"     # PEAL = call — amber
C_CLUE = "#2DD4BF"     # the purpose clause "so that … no longer discrimination" — teal
C_SIGN = "#60A5FA"     # signed — blue
C_APPR = "#C4B5FD"     # approved — lavender
C_RENEW = "#FB923C"    # renewed — orange
C_P1, C_P2 = "#FDBA74", "#93C5FD"     # the two groups of people at the doors
LAMP = "#FDE68A"

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["RE = ወደ ኋላ (back)", "REPEAL = መሻር (cancel a law)", "ተመሳሳዩ → cancelled"]

_vs.SUB_COLOURS += [(r"REPEALED|REPEAL\b|repealed", C_WORD), (r"\bRE\b", C_RE), (r"\bPEAL\b", C_PEAL),
                    (r"no longer discrimination", C_CLUE), (r"renewed", C_RENEW), (r"approved", C_APPR),
                    (r"signed", C_SIGN)]

if PORTRAIT:
    M = dict(title=(L["cx"], 4.4), tsz=72, tags=((L["cx"] - 1.6, 2.6), (L["cx"] + 1.6, 2.6)), tagsz=30,
             qm=(L["cx"], 1.2),
             w0=(L["cx"], 4.3), wsz=64, wy=4.3, icon_y=2.8, lab_y=1.95, ttres_y=-0.5)
else:
    M = dict(title=(0.0, 2.65), tsz=110, tags=((-4.3, 0.35), (4.3, 0.35)), tagsz=40,
             qm=(0.0, -0.9), dirs=((0.0, -0.35), (0.0, -1.3)), psz=34, strip_y=-2.2,
             w0=(0.0, 2.4), wsz=110, wy=2.4, icon_y=0.55, lab_y=-0.4)


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(s):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in s)


def txt(s, size, color=INK, weight=BOLD):
    return (am if is_am(s) else lat)(s, size, color=color, weight=weight)


def pill(parts, color, size=26, fill=BG, buff=0.15):
    items = [p if isinstance(p, Mobject) else txt(p, size, color) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=buff)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.4, height=t.height + 0.28, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def neutral_tag(text, size):
    t = lat(text, size, color=INK, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.6, height=t.height + 0.4, stroke_color=INK,
                           stroke_width=3, fill_color=C_CARD, fill_opacity=1)
    return VGroup(box, t.move_to(box))


def cross(color=INK, r=0.2, w=8):
    return VGroup(Line(UL * r, DR * r, stroke_width=w, color=color), Line(UR * r, DL * r, stroke_width=w, color=color))


def re_word(rest, size, col_rest, col_re=C_ACC):
    """'RE' + the rest of a word, RE in its own colour (a colour flash, never a size change)."""
    a = lat("RE", size, color=col_re, weight=BOLD)
    b = lat(rest, size, color=col_rest, weight=BOLD)
    return VGroup(a, b).arrange(RIGHT, buff=0.02, aligned_edge=DOWN)


def stamp_mark(word, size, color=C_WORD, angle=0.22):
    t = lat(word, size, color=color, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3, height=t.height + 0.22, stroke_color=color,
                           stroke_width=5, fill_color=BG, fill_opacity=0.85)
    return VGroup(box, t.move_to(box)).rotate(angle).set_z_index(9)


def building(s=1.0, color="#CBD5E1"):
    """a government building: roof, four columns, steps."""
    roof = Polygon([-1.0, 0.55, 0], [1.0, 0.55, 0], [0, 1.05, 0], fill_color=color, fill_opacity=0.25,
                   stroke_color=color, stroke_width=4)
    cols = VGroup(*[Rectangle(width=0.16, height=0.9, fill_color=color, fill_opacity=0.25, stroke_color=color,
                              stroke_width=3).move_to([x, 0.05, 0]) for x in (-0.66, -0.22, 0.22, 0.66)])
    beam = Rectangle(width=1.9, height=0.12, fill_color=color, fill_opacity=0.5, stroke_color=color,
                     stroke_width=3).move_to([0, 0.52, 0])
    base = Rectangle(width=2.1, height=0.16, fill_color=color, fill_opacity=0.5, stroke_color=color,
                     stroke_width=3).move_to([0, -0.5, 0])
    return VGroup(roof, beam, cols, base).scale(s)


def magnifier(s=1.0, color=C_CLUE):
    ring = Circle(radius=0.32, stroke_color=color, stroke_width=7, fill_color=color, fill_opacity=0.12)
    handle = Line(ring.point_at_angle(-PI / 4), ring.point_at_angle(-PI / 4) + DR * 0.36, stroke_color=color,
                  stroke_width=10)
    return VGroup(ring, handle).scale(s)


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


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q11"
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
            elif cid in ("recap", "whynot", "outro"):   # one step per spoken sentence (gap-0.5 onsets: exactly 3)
                o = self._ons(cid, 0.5)
                c.onsets = o[:3] if len(o) >= 3 else [c.dur * f for f in (0.02, 0.38, 0.68)]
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

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def step(self, c, rt):
        """a run_time that never runs past the voice."""
        return max(FPS, min(rt, c.left(0.6)))

    def header(self, parts, size=40, y=None):
        items = [p if isinstance(p, Mobject) else txt(p[0], size, p[1]) for p in parts]
        h = VGroup(*items).arrange(RIGHT, buff=0.2)
        fit(h, L["max_w"] - 0.3)
        return h.move_to(P(L["cx"], (4.75 if PORTRAIT else 3.35) if y is None else y))

    # ------------------------------------------------------------------ question card (a sentence stem)
    def build_question(self, q, highlight=("repealed",)):
        card = super().build_question(q, highlight=highlight)
        self.q_hl.set_color(C_WORD)
        self.q_word = self.q_hl[0] if len(self.q_hl) else self.q_stem
        # the clue words (purpose clause), word by word: "no | longer" may wrap over a line break in 9:16
        self.q_clue = VGroup()
        for w in ("so", "that", "no", "longer", "discrimination"):
            for line in self.q_stem:
                g = find_word(line, w)
                if g is not None:
                    self.q_clue.add(g)
                    break
        chip = self.badge("SYNONYM ≈ ?", color=C_ACC, size=22)
        chip.scale_to_fit_height(self.q_badge.height * 0.92)
        row = VGroup(self.q_badge.copy(), chip.copy()).arrange(RIGHT, buff=0.25)
        k = min(1.0, L["max_w"] / row.width)
        y = self.q_badge.get_y()
        self.q_badge.scale(k)
        chip.scale(k)
        self.q_badge.move_to([L["cx"] - (chip.width + 0.25 * k) / 2, y, 0])
        chip.next_to(self.q_badge, RIGHT, buff=0.25 * k)
        card.add(chip)
        self.q_instr = chip
        if not PORTRAIT:
            card.scale(0.93, about_edge=UP)   # leave room for a two-line subtitle under row D
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        doc = law_doc(0.62 if PORTRAIT else 0.85)
        word = lat("REPEALED", M["tsz"], color=C_WORD, weight=BOLD)
        title = VGroup(doc, word).arrange(RIGHT, buff=0.35)
        fit(title, L["max_w"])
        title.move_to(P(*M["title"]))
        self.sfx("whoosh", -8)
        self.play(FadeIn(word, scale=1.3), FadeIn(doc, shift=RIGHT * 0.3), run_time=max(0.3, c.t(0.1)))
        tc, tr = neutral_tag("cancelled?", M["tagsz"]), neutral_tag("renewed?", M["tagsz"])
        tc.move_to(P(*M["tags"][0]))
        tr.move_to(P(*M["tags"][1]))
        qm = lat("?", 84 if PORTRAIT else 100, color=C_ACC, weight=BOLD).move_to(P(*M["qm"]))
        self.until_at(c, "ካንስልድ")
        self.sfx("pop", -10)
        self.play(FadeIn(tc, shift=UP * 0.3), run_time=0.35)
        self.until_at(c, "ሪኒውድ")
        self.sfx("pop", -10)
        self.play(FadeIn(tr, shift=UP * 0.3), FadeIn(qm, scale=0.5), run_time=0.35)
        self.play(Wiggle(qm, scale_value=1.25), run_time=self.step(c, 0.7))
        self.title_w, self.tags, self.hook_qm = title, (tc, tr), qm
        self.hook = VGroup(title, tc, tr, qm)
        self.tail(c)

    def beat_hook2(self, c):
        """both are options: one ENDS the law, one RENEWS it — which goes where? (nothing decided); then the clue."""
        tc, tr = self.tags
        sz = M["psz"]
        both = am("ሁለቱም በአማራጮቹ ውስጥ · both are options", sz - 8, color=DIM, weight=BOLD)
        both.next_to(self.title_w, DOWN, buff=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(both, shift=UP * 0.1), Circumscribe(tc, color=C_ACC, buff=0.06),
                  Circumscribe(tr, color=C_ACC, buff=0.06), run_time=max(0.4, c.t(0.08)))
        d1 = pill([cross(INK, 0.15, 6), am("ሕጉን ያጠፋል · ends the law", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD, buff=0.25)
        d2 = pill([renew_icon(0.5, INK), am("ሕጉን ያድሳል · renews it", sz - 8, color=INK, weight=BOLD)],
                  INK, sz, fill=C_CARD, buff=0.25)
        d1.move_to(P(*M["dirs"][0]))
        d2.move_to(P(*M["dirs"][1]))
        links = VGroup()
        for d in (d1, d2):
            for t, side in ((tc, RIGHT), (tr, LEFT)):
                a = t.get_right() if side is RIGHT else t.get_left()
                b = d.get_left() if side is RIGHT else d.get_right()
                links.add(DashedLine(a, b, dash_length=0.12, color=DIM, stroke_width=3))
        self.until_at(c, "አንዱ")
        self.sfx("pop", -12)
        self.play(FadeIn(d1, shift=UP * 0.2), Create(links[0:2]), FadeOut(self.hook_qm, scale=0.5), run_time=0.45)
        self.remove(self.hook_qm)
        self.until_at(c, "ሌላው")
        self.sfx("pop", -12)
        self.play(FadeIn(d2, shift=UP * 0.2), Create(links[2:4]), run_time=0.45)
        self.until_at(c, "ፍንጩ")
        s = "… so that there will be no longer discrimination"
        strip = lat(s, 28, color=INK, weight=BOLD, t2c={"no longer discrimination": C_CLUE})
        mg = magnifier(0.7)
        grp = VGroup(mg, strip).arrange(RIGHT, buff=0.3)
        fit(grp, L["max_w"] - 0.4)
        grp.move_to(P(0, M["strip_y"]))
        self.sfx("whoosh", -12)
        self.play(FadeIn(strip, shift=UP * 0.15), FadeIn(mg, shift=LEFT * 0.3), run_time=0.5)
        self.play(mg.animate.shift(RIGHT * (strip.get_right()[0] - mg.get_right()[0] - 0.5)),
                  run_time=self.step(c, 1.6), rate_func=there_and_back)
        self.hook = VGroup(self.title_w, tc, tr, both, d1, d2, links, grp)
        self.tail(c)

    # ------------------------------------------------------------------ question card beats
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.until_at(c, "መንግሥት", 0.3)
        self.play(Write(self.q_stem), run_time=self.step(c, 3.2))
        self.until_at(c, "በዘር")
        seg = [g for g in (find_word(line, "segregating") for line in self.q_stem) if g is not None]
        if seg:
            self.play(Circumscribe(seg[0], color=DIM, buff=0.05), run_time=self.step(c, 0.8))
        self.until_at(c, "ሪፒልድ")
        self.sfx("pop", -12)
        self.play(Circumscribe(self.q_word, color=C_WORD, buff=0.06), run_time=self.step(c, 0.7))
        self.play(Wiggle(self.q_word, scale_value=1.0, rotation_angle=0.03 * TAU), run_time=self.step(c, 0.6))
        self.tail(c)

    def beat_q2(self, c):
        self.until_at(c, "መድልዎ", 0.2)
        self.sfx("pop", -14)
        self.play(*[g.animate.set_color(C_CLUE) for g in self.q_clue], run_time=self.step(c, 0.5))
        self.play(Circumscribe(self.q_clue[2:], color=C_CLUE, buff=0.05), run_time=self.step(c, 0.8))
        self.until_at(c, "ሪፒልድ ለሚለው")
        self.sfx("pop", -12)
        self.play(FadeIn(self.q_instr, shift=LEFT * 0.2), Circumscribe(self.q_word, color=C_WORD, buff=0.06),
                  run_time=0.55)
        self.until_at(c, "በትርጉም")
        self.play(Circumscribe(self.q_instr, color=C_ACC, buff=0.06), run_time=self.step(c, 0.7))
        self.tail(c)

    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            if i:
                self.until_at(c, mk, 0.05)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=min(0.3, c.left(0.3)))
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=min(0.3, c.left(0.3)))
        self.wait(max(FPS, c.left(0.2)))

    # ------------------------------------------------------------------ trap: D renewed
    def beat_trap(self, c):
        D = self.opts[3]
        self.until_at(c, "ዲ ነው", 0.1)
        self.sfx("pop", -12)
        self.play(D[0].animate.set_stroke(C_ACC, width=5), run_time=0.4)
        self.until_at(c, "ሪፒልድና")
        re_stem = self.q_word[0:2]
        ren = find_word(D[2][0], "renewed")
        re_opt = ren[0:2] if ren is not None else D[2][0][0:2]
        sz = 24
        chip1 = self.row_chip(3, [re_word("pealed", sz, C_WORD), lat("·", sz, color=DIM), re_word("newed", sz, INK),
                                  lat("?", sz + 4, color=C_ACC, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(re_stem.animate.set_color(C_ACC), re_opt.animate.set_color(C_ACC), FadeIn(chip1, shift=LEFT * 0.2),
                  run_time=0.45)
        self.play(Circumscribe(re_stem, color=C_ACC, buff=0.04), Circumscribe(re_opt, color=C_ACC, buff=0.04),
                  run_time=self.step(c, 0.7))
        self.until_at(c, "ግን")
        chip2 = self.row_chip(3, [cross(C_WORD, 0.12, 5), lat("↔", sz + 2, color=C_ACC, weight=BOLD),
                                  renew_icon(0.32, C_RENEW), am("ትርጉማቸው ተቃራኒ · opposite", sz - 2, color=INK,
                                                                weight=BOLD)], color=C_ACC)
        self.sfx("boing", -12)
        self.play(FadeOut(chip1, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.45)
        self.remove(chip1)
        self.play(Wiggle(chip2[1][1]), run_time=self.step(c, 0.7))
        self.tail(c)

    # ------------------------------------------------------------------ split: RE + PEAL + ED
    def beat_split(self, c, quick=False):
        word = lat("REPEALED", M["wsz"], color=C_WORD, weight=BOLD).move_to(P(*M["w0"]))
        fit(word, L["max_w"])
        self.sfx("whoosh", -10)
        self.play(FadeIn(word, scale=1.2), run_time=0.4 if quick else c.t(0.05))
        parts = [word[0:2], word[2:6], word[6:8]]
        cols = (C_RE, C_PEAL, DIM)
        if not quick:
            self.until_at(c, "እንክፈለው")
        tiles = VGroup(*[RoundedRectangle(corner_radius=0.14, width=p.width + 0.45, height=word.height + 0.45,
                                          stroke_color=col, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
                         for p, col in zip(parts, cols)])
        pls = [lat("+", 44 if PORTRAIT else 60, color=INK, weight=BOLD) for _ in range(2)]
        row = VGroup(tiles[0], pls[0], tiles[1], pls[1], tiles[2]).arrange(RIGHT, buff=0.22 if PORTRAIT else 0.45)
        k = min(1.0, L["max_w"] / row.width)
        row.scale(k).move_to([L["cx"], M["wy"], 0])
        tiles.set_z_index(-1)
        self.sfx("pop", -10)
        self.play(*[p.animate.set_color(col).scale(k).move_to(b) for p, b, col in zip(parts, tiles, cols)],
                  *[FadeIn(b) for b in tiles], *[FadeIn(p) for p in pls], run_time=0.55)
        sz = 26 if PORTRAIT else 34
        icons = [back_icon(0.75 if PORTRAIT else 1.0, C_RE), call_icon(0.8 if PORTRAIT else 1.05, C_PEAL)]
        labs = [VGroup(am("ወደ ኋላ", sz + 4, color=C_RE, weight=BOLD), lat("back", sz - 6, color=DIM)),
                VGroup(am("መጥራት", sz + 4, color=C_PEAL, weight=BOLD), lat("call", sz - 6, color=DIM))]
        if not PORTRAIT:
            labs[0].add(lat("return · recall", sz - 10, color=INK, weight=BOLD, t2c={"re": C_RE}))
            labs[1].add(lat("appeal", sz - 10, color=INK, weight=BOLD, t2c={"peal": C_PEAL}))
        ed = VGroup(lat("-ED", sz, color=DIM, weight=BOLD), am("ያለፈ · past", sz - 4, color=DIM, weight=BOLD))
        for k_, g in enumerate(labs):
            icons[k_].move_to([tiles[k_].get_x(), M["icon_y"], 0])
            g.arrange(DOWN, buff=0.08)
            g.move_to([tiles[k_].get_x(), 0, 0]).align_to(UP * M["lab_y"], UP)
        ed.arrange(DOWN, buff=0.06).move_to([tiles[2].get_x(), M["icon_y"], 0])
        self.split_parts = dict(word=word, parts=parts, tiles=tiles, icons=icons, labs=labs)
        marks = ("ሪ፣", "ፒል") if not quick else (None, "ፒል")
        shown = VGroup()
        for k_, (ic, lab, col, mk) in enumerate(zip(icons, labs, cols, marks)):
            if mk is not None:
                self.until_at(c, mk)
            self.sfx("pop", -12)
            self.play(FadeIn(ic, scale=0.6), FadeIn(lab, shift=UP * 0.15), tiles[k_].animate.set_stroke(col, 6),
                      run_time=0.4)
            shown.add(ic, lab)
        self.play(FadeIn(ed), run_time=0.3)
        if not quick:
            self.play(Circumscribe(shown, color=C_ACC, buff=0.15), run_time=self.step(c, 0.6))
            self.tail(c)

    # ------------------------------------------------------------------ meaning: call a law back = revoke it
    def beat_meaning(self, c):
        sz = 40
        eq = VGroup(pill(["RE"], C_RE, sz), lat("+", sz, weight=BOLD), pill(["PEAL"], C_PEAL, sz),
                    lat("=", sz, weight=BOLD), lat("REPEAL", sz + 6, color=C_WORD, weight=BOLD), lat("=", sz, weight=BOLD),
                    am("መልሶ መጥራት", sz - 4, color=INK, weight=BOLD), lat("(call back)", sz - 14, color=DIM)
                    ).arrange(RIGHT, buff=0.22)
        fit(eq)
        eq.move_to([0, 2.75, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(eq, shift=DOWN * 0.2), run_time=self.step(c, 0.6))
        gov = building(1.0).move_to([-5.2, 0.1, 0])
        gl = VGroup(am("መንግሥት", 26, color="#CBD5E1", weight=BOLD), lat("government", 18, color=DIM)
                    ).arrange(DOWN, buff=0.04).next_to(gov, DOWN, buff=0.15)
        board = RoundedRectangle(corner_radius=0.12, width=2.5, height=2.6, stroke_color=DIM, stroke_width=3,
                                 fill_color=C_PANEL, fill_opacity=1).move_to([-1.3, 0.2, 0])
        bl = VGroup(am("የሕዝብ ማስታወቂያ", 22, color=DIM, weight=BOLD), lat("public notice board", 16, color=DIM)
                    ).arrange(DOWN, buff=0.03).next_to(board, DOWN, buff=0.12)
        doc = law_doc(0.95).move_to(board.get_center() + DOWN * 0.05).set_z_index(3)
        pin = Dot(doc.get_top() + DOWN * 0.08, radius=0.07, color=C_BAD).set_z_index(4)
        self.play(FadeIn(gov), FadeIn(gl), FadeIn(board), FadeIn(bl), FadeIn(doc, shift=DOWN * 0.2), FadeIn(pin),
                  run_time=0.5)
        self.until_at(c, "መልሶ", 0.15)
        arc = CurvedArrow(board.get_top() + LEFT * 0.2 + UP * 0.1, gov.get_top() + UP * 0.1, angle=PI / 3,
                          color=C_RE, stroke_width=6)
        call = call_icon(0.5, C_PEAL).next_to(gov, UP, buff=0.35).shift(RIGHT * 0.4)
        self.sfx("whoosh", -12)
        self.play(FadeIn(call, scale=0.6), Create(arc), run_time=0.5)
        self.play(FadeOut(pin), doc.animate.scale(0.62).move_to(gov.get_center() + UP * 0.05), run_time=0.7,
                  rate_func=smooth)
        self.until_at(c, "በይፋ", 0.1)
        st = stamp_mark("REPEALED", 22).move_to(doc)
        res = pill(["REPEAL", "=", "ሕግን በይፋ መሻር"], C_WORD, 30)
        fit(res, 5.4)
        res.move_to([3.55, 0.75, 0])
        self.sfx("thud", -12)
        self.play(FadeIn(st, scale=1.6), doc.animate.set_opacity(0.55), FadeIn(res, shift=LEFT * 0.2),
                  run_time=0.45)
        self.until_at(c, "መሰረዝ", 0.1)
        res2 = pill(["=", "መሰረዝ", lat("(officially cancel a law)", 18, color=DIM)], C_WORD, 30)
        fit(res2, 5.4)
        res2.move_to([3.55, -0.55, 0])
        self.sfx("ding", -12)
        self.play(FadeIn(res2, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(VGroup(res, res2), color=C_ACC, buff=0.1), run_time=self.step(c, 0.7))
        self.tail(c)

    # ------------------------------------------------------------------ clue: the purpose clause ends the wall
    def build_doors(self, cx, y, s=1.0):
        d1 = door(s, (C_P1,))
        d2 = door(s, (C_P2,))
        gap = 0.55 * s
        d1.move_to([cx - d1.width / 2 - gap / 2, y, 0])
        d2.move_to([cx + d2.width / 2 + gap / 2, y, 0])
        wall = Rectangle(width=gap * 0.6, height=d1.height + 0.3 * s, fill_color="#64748B", fill_opacity=1,
                         stroke_color=INK, stroke_width=2).move_to([cx, d1.get_y() + 0.05 * s, 0])
        bricks = VGroup(*[Line([cx - gap * 0.3, wall.get_bottom()[1] + k * 0.3 * s, 0],
                               [cx + gap * 0.3, wall.get_bottom()[1] + k * 0.3 * s, 0], stroke_color="#334155",
                               stroke_width=2) for k in range(1, int(wall.height / (0.3 * s)))])
        p1 = person(0.5 * s, C_P1).next_to(d1.frame, DOWN, buff=-0.35 * s)
        p2 = person(0.5 * s, C_P2).next_to(d2.frame, DOWN, buff=-0.35 * s)
        return dict(d1=d1, d2=d2, wall=VGroup(wall, bricks), p1=p1.set_z_index(4), p2=p2.set_z_index(4), cx=cx,
                    y=y, s=s)

    def merge_doors(self, D, rt):
        """the wall drops; the two doors become one wide door for everyone; both people walk to it together."""
        s = D["s"]
        big = door(s, (C_P1, C_P2), w=1.55).move_to([D["cx"], D["d1"].get_y(), 0])
        pair = VGroup(D["d1"], D["d2"])
        self.remove(D["d1"], D["d2"])
        self.add(pair)
        self.play(FadeOut(D["wall"], shift=DOWN * 0.6), ReplacementTransform(pair, big),
                  D["p1"].animate.move_to(big.frame.get_bottom() + UP * 0.35 * s + LEFT * 0.35 * s),
                  D["p2"].animate.move_to(big.frame.get_bottom() + UP * 0.35 * s + RIGHT * 0.35 * s),
                  run_time=rt)
        D["big"] = big
        return big

    def beat_clue(self, c):
        s = "… so that there will be no longer discrimination"
        strip = lat(s, 34, color=INK, weight=BOLD, t2c={"no longer discrimination": C_CLUE, "so that": C_CLUE})
        mg = magnifier(0.9)
        top = VGroup(mg, strip).arrange(RIGHT, buff=0.3)
        fit(top)
        top.move_to([0, 3.1, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(top, shift=DOWN * 0.15), run_time=self.step(c, 0.6))
        D = self.build_doors(-2.2, -0.35, 1.05)
        law = law_doc(0.8).move_to([2.6, 0.2, 0])
        ll = VGroup(am("የሚለያየው ሕግ", 26, color=INK, weight=BOLD), lat("segregation law", 18, color=DIM)
                    ).arrange(DOWN, buff=0.04).next_to(law, DOWN, buff=0.15)
        link = DashedLine(law.get_left() + LEFT * 0.1, D["wall"].get_right() + RIGHT * 0.15 + UP * 0.3,
                          dash_length=0.1, color=DIM, stroke_width=3)
        self.until_at(c, "ዓላማው", 0.1)
        purpose = pill(["ዓላማ", lat("· purpose", 20, color=DIM)], C_CLUE, 26).move_to([0, 2.2, 0])
        self.sfx("pop", -12)
        self.play(FadeIn(purpose, shift=DOWN * 0.15), Circumscribe(strip, color=C_CLUE, buff=0.08), run_time=0.6)
        self.until_at(c, "መድልዎ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(D["d1"]), FadeIn(D["d2"]), FadeIn(D["wall"], shift=UP * 0.3),
                  FadeIn(D["p1"], shift=RIGHT * 0.2), FadeIn(D["p2"], shift=LEFT * 0.2), run_time=0.55)
        self.play(FadeIn(law, shift=LEFT * 0.2), FadeIn(ll), Create(link), run_time=0.5)
        self.until_at(c, "የሚለያየው", 0.1)
        st = stamp_mark("REPEALED", 22).move_to(law)
        self.sfx("thud", -12)
        self.play(Circumscribe(law, color=C_WORD, buff=0.1), run_time=0.4)
        self.play(FadeIn(st, scale=1.6), law.animate.set_opacity(0.45), FadeOut(link), run_time=0.4)
        self.until_at(c, "መሰረዝ", 0.2)
        res = pill(["→", "ሕጉ መሰረዝ አለበት", lat("· the law must go", 18, color=DIM)], C_WORD, 24)
        res.move_to([2.6, -2.05, 0])
        self.merge_doors(D, 0.7)
        self.play(FadeIn(res, shift=UP * 0.15), run_time=self.step(c, 0.4))
        self.tail(c)

    # ------------------------------------------------------------------ the life of a law (live "in force" meter)
    def beat_cycle(self, c):
        head = self.header([("የሕግ ዑደት", INK), lat("· the life of a law", 30, color=DIM, weight=BOLD)], y=3.35)
        doc = law_doc(1.25).move_to([-4.6, 0.75, 0])
        self.level = ValueTracker(0.0)
        W = 2.9
        bar_bg = RoundedRectangle(corner_radius=0.12, width=W, height=0.34, stroke_color=DIM, stroke_width=2,
                                  fill_color=C_PANEL, fill_opacity=1).move_to([-4.6, -1.35, 0])
        x0 = bar_bg.get_left()[0]
        fill = Rectangle(width=W, height=0.3, stroke_width=0, fill_color=LAMP, fill_opacity=0.9)
        fill.add_updater(lambda m: m.stretch_to_fit_width(max(0.02, W * self.level.get_value()))
                         .move_to([x0 + max(0.02, W * self.level.get_value()) / 2, bar_bg.get_y(), 0]))
        lamp = Circle(radius=0.22, stroke_color=LAMP, stroke_width=3).next_to(bar_bg, LEFT, buff=0.2)
        lamp.add_updater(lambda m: m.set_fill(LAMP, opacity=0.08 + 0.9 * self.level.get_value()))
        bl = VGroup(am("ሕጉ በሥራ ላይ", 24, color=INK, weight=BOLD), lat("in force", 18, color=DIM)
                    ).arrange(RIGHT, buff=0.15).next_to(bar_bg, DOWN, buff=0.15)
        meter = VGroup(bar_bg, fill, lamp, bl)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(doc, shift=UP * 0.2), FadeIn(bar_bg), FadeIn(lamp),
                  FadeIn(bl), run_time=self.step(c, 0.5))
        self.add(fill)
        sz = 30
        rows_spec = [("ሳይንድ", pen_icon(0.55, C_SIGN), "signed", C_SIGN, "ተፈረመ"),
                     ("አፕሩቭድና", stamp_icon(0.6, C_APPR), "approved", C_APPR, "ጸደቀ"),
                     ("ሪኒውድ", renew_icon(0.6, C_RENEW), "renewed", C_RENEW, "ታደሰ")]
        ys = (2.15, 1.05, -0.05)
        rows = VGroup()
        for (mk, ic, w, col, am_w), y in zip(rows_spec, ys):
            r = VGroup(ic, pill([w, lat("·", sz - 8, color=DIM), am(am_w, sz - 6, color=col, weight=BOLD)], col, sz - 4),
                       lat("→", sz, weight=BOLD), am("ሕጉ ይቀጥላል", sz - 6, color=INK, weight=BOLD)).arrange(RIGHT, buff=0.25)
            r.move_to([0, y, 0]).align_to(P(-1.9, 0), LEFT)
            rows.add(r)
        for k, ((mk, *_), r) in enumerate(zip(rows_spec, rows)):
            self.until_at(c, mk, 0.1)
            self.sfx("pop", -12)
            anims = [FadeIn(r, shift=LEFT * 0.3)]
            if k == 0:
                self.frozen(fill, FadeIn(r, shift=LEFT * 0.3), run_time=0.35)
                self.play(self.level.animate.set_value(1.0), run_time=0.5)
            else:
                self.play(*anims, Indicate(doc, color=r[1][0].get_stroke_color(), scale_factor=1.0), run_time=0.4)
                self.play(self.level.animate.set_value(0.8), run_time=0.15)
                self.play(self.level.animate.set_value(1.0), run_time=0.2)
        self.until_at(c, "ያቆያሉ", 0.1)
        box = DashedVMobject(SurroundingRectangle(rows, buff=0.15, corner_radius=0.15, color=LAMP, stroke_width=3),
                             num_dashes=70)
        keep = pill([am("ሕጉን ያቆያሉ", 24, color=LAMP, weight=BOLD), lat("· keep the law", 18, color=DIM)], LAMP, 24)
        keep.move_to(box.get_corner(UR) + LEFT * (keep.width / 2 + 0.3) + UP * 0.02).set_z_index(5)
        self.play(Create(box), FadeIn(keep, scale=0.8), run_time=0.5)
        self.until_at(c, "ሪፒልድ ግን", 0.1)
        rep = VGroup(cross(C_WORD, 0.2, 8), pill(["REPEALED", lat("·", sz - 8, color=DIM),
                                                  am("ተሻረ", sz - 6, color=C_WORD, weight=BOLD)], C_WORD, sz - 4),
                     lat("→", sz, weight=BOLD), am("ሕጉ ይጠፋል", sz - 6, color=C_WORD, weight=BOLD)).arrange(RIGHT, buff=0.25)
        rep.move_to([0, -1.55, 0]).align_to(P(-1.9, 0), LEFT)
        self.sfx("pop", -10)
        self.play(FadeIn(rep, shift=LEFT * 0.3), run_time=0.4)
        self.until_at(c, "ያጠፋዋል", 0.15)
        st = stamp_mark("REPEALED", 28).move_to(doc)
        self.sfx("thud", -12)
        self.play(FadeIn(st, scale=1.6), doc.animate.set_opacity(0.4), self.level.animate.set_value(0.0),
                  run_time=self.step(c, 0.9))
        self.play(Circumscribe(rep, color=C_WORD, buff=0.1), run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        sz = 24
        self.beat_why_wrong(c, {"A": [pen_icon(0.36, C_SIGN), am("ሕጉን ሥራ ላይ ያውላል · puts it in force", sz, color=INK,
                                                                     weight=BOLD)],
                                "C": [stamp_icon(0.38, C_APPR), am("ሕጉን ያጸድቃል · approves it", sz, color=INK,
                                                                   weight=BOLD)],
                                "D": [renew_icon(0.38, C_RENEW), am("ሕጉን ያድሳል · renews it", sz, color=INK,
                                                                    weight=BOLD)]})
        self.wait(max(FPS, c.left(0.3)))

    def beat_tip(self, c):
        f = 30 if PORTRAIT else 36
        body = [am("ቃሉን ባታውቁት እንኳ…", f, weight=BOLD),
                VGroup(magnifier(0.6), am("ዐረፍተ ነገሩ ፍንጭ ይሰጣል", f - 2, weight=BOLD)).arrange(RIGHT, buff=0.25),
                VGroup(lat("so that … no longer discrimination", f - 8, color=C_CLUE, weight=BOLD), lat("→", f, weight=BOLD),
                       am("ዓላማ (purpose)", f - 2, color=C_CLUE, weight=BOLD)).arrange(RIGHT, buff=0.2)]
        g = self.card("የፈተና ምክር · context clue", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for marker, b in (("ቃሉን", content[1]), ("ዐረፍተ", content[2]), ("ዓላማውን", content[3])):
            self.until_at(c, marker)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(content[3], color=C_ACC, buff=0.08), run_time=self.step(c, 0.6))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok
    def beat_tt_split_result(self, c):
        self.until_at(c, "ሪፒል፣")
        res = pill(["REPEAL", "=", "ሕጉን መሻር"], C_WORD, 30)
        sub2 = lat("(call back → cancel a law)", 22, color=DIM).next_to(res, DOWN, buff=0.12)
        grp = VGroup(res, sub2)
        fit(grp)
        grp.move_to([L["cx"], M["ttres_y"], 0])
        self.sfx("ding", -10)
        self.play(FadeIn(grp, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(res, color=C_ACC, buff=0.06), run_time=self.step(c, 0.6))
        self.tail(c)

    def beat_tt_test(self, c):
        strip = VGroup(magnifier(0.55), lat("no longer discrimination", 30, color=C_CLUE, weight=BOLD)
                       ).arrange(RIGHT, buff=0.2)
        fit(strip)
        strip.move_to([L["cx"], 4.8, 0])
        D = self.build_doors(L["cx"] - 1.05, 2.45, 1.15)
        law = law_doc(0.85).move_to([L["cx"] + 2.15, 2.6, 0])
        self.play(FadeIn(strip, shift=DOWN * 0.15), FadeIn(D["d1"]), FadeIn(D["d2"]), FadeIn(D["wall"]),
                  FadeIn(D["p1"]), FadeIn(D["p2"]), FadeIn(law, shift=LEFT * 0.2), run_time=0.5)
        self.until_at(c, "ሕጉ መሰረዝ", 0.15)
        st = stamp_mark("REPEALED", 20).move_to(law)
        self.sfx("thud", -12)
        self.play(FadeIn(st, scale=1.6), law.animate.set_opacity(0.45), run_time=0.35)
        self.merge_doors(D, 0.7)
        self.until_at(c, "ተመሳሳዩ", 0.1)
        eqp = pill(["REPEALED", "≈", "cancelled"], C_WORD, 30)
        fit(eqp)
        eqp.move_to([L["cx"], -0.35, 0])
        fails = VGroup(*[pill([w, x_mark(r=0.13)], col, 24) for w, col in
                         (("renewed", C_RENEW), ("approved", C_APPR), ("signed", C_SIGN))]).arrange(RIGHT, buff=0.15)
        fit(fails)
        fails.move_to([L["cx"], -1.45, 0])
        self.sfx("ding", -10)
        self.play(FadeIn(eqp, scale=1.1), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in fails], lag_ratio=0.25), run_time=self.step(c, 0.6))
        self.play(Circumscribe(eqp, color=C_ACC, buff=0.08), run_time=self.step(c, 0.6))
        self.tail(c)


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)
        r[2].set_color(INK)
    scene.q_word.set_color(C_WORD)


# =============================================================== YouTube 16:9
class YouTube(Q11):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.04))
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("split") as c:
            self.clear(c.t(0.05))
            self.beat_split(c)
        with self.cue("meaning") as c:
            self.clear(c.t(0.04))
            self.beat_meaning(c)
        with self.cue("clue") as c:
            self.clear(c.t(0.03))
            self.beat_clue(c)
        with self.cue("cycle") as c:
            self.clear(c.t(0.03))
            self.beat_cycle(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.05))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.05))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 12, "BODY — ቀጣዩ ቃል")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q11):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.04))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            self.until_at(c, "መንግሥት", 0.2)
            self.play(Write(self.q_stem), run_time=self.step(c, 2.2))
            self.until_at(c, "ሪፒልድ")
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_word, color=C_WORD, buff=0.06), run_time=0.5)
            self.until_at(c, "በትርጉም")
            self.play(FadeIn(self.q_instr, shift=LEFT * 0.2), run_time=0.4)
            self.play(Circumscribe(self.q_instr, color=C_ACC, buff=0.06), run_time=self.step(c, 0.7))
            self.tail(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_split") as c:
            self.clear(0.3)
            self.beat_split(c, quick=True)
            self.beat_tt_split_result(c)
        with self.cue("tt_test") as c:
            self.clear(0.3)
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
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
