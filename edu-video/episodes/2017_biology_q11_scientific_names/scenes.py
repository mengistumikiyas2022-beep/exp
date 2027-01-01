"""2017 E.C. Biology · Question 11 — how should students write the scientific names of human being, dog and
housefly? Answer B: Homo sapiens, Canis familiaris and Musca domestica.

Biology: binomial nomenclature (Carolus Linnaeus) gives every species a two-word name, Genus + specific epithet.
The genus name always starts with a capital letter; the species word (specific epithet) is written entirely in small
letters, even when it comes from a place or a person. In print the whole name is italic; written by hand, each of
the two words is underlined separately. A (the trap: "it is a name, so capitalise both words", like Addis Ababa)
capitalises the species words; C writes the genus "homo" small; D writes the genus "musca" small.

What the animation shows:
    * hook: two identical plates "Homo Sapiens ?" and "Homo sapiens ?" (neither singled out); the second words are
      boxed, then the capital S and the small s.
    * question card: option names set in italic, as printed names should be; the organism words in the stem are
      coloured; reading the options boxes the letters the narrator describes (all capitals · H C M · h · m).
    * trap: option A boxed; a panel "Addis Ababa ⇒ Homo Sapiens ?" and the capital S / F / D are circled.
    * binomial: big "Homo sapiens", a brace under each word with a live word counter (→ 2), "Binomial
      nomenclature" (bi = 2, nomen = name) and a Carolus Linnaeus chip.
    * genus: a table of the three organisms (icons) with a Genus slot and a species slot; the genus words appear
      small (homo, canis, musca) and flip to capitals (Homo, Canis, Musca), capital boxes + rule chip.
    * species: the species words appear capitalised (the trap) and flip to all-small letters, underlined, rule chip.
    * italic: print panel — upright "Homo sapiens" slants to italic; hand panel — notebook line, each word
      underlined separately.
    * answer B; why A / C / D fail: the wrong letters boxed red with a chip each (S → s, h → H, m → M); exam tip
      card; recap; next Q12.
Colour code: genus / capital letter → blue · species / small letter → orange · print / italic → teal ·
handwriting / underline → pink · human / dog / housefly → pink / tan / slate icons.
"""
import json
import re
import sys
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import qa_kit as _qk  # noqa: E402
import voicesync as _vs  # noqa: E402
import soundfile as _sf  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import C_DOG, C_FLY, C_HUM, dog_icon, fly_icon, human_icon  # noqa: E402

SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

C_GEN = "#60A5FA"     # genus · capital letter
C_SPE = "#FB923C"     # species · small letters
C_PRINT = "#2DD4BF"   # print · italic
C_HAND = "#F472B6"    # handwriting · underline

ORGS = [
    dict(key="human", am="ሰው", en="human being", icon=human_icon, col=C_HUM, genus="Homo", species="sapiens", mk="የሰው"),
    dict(key="dog", am="ውሻ", en="dog", icon=dog_icon, col=C_DOG, genus="Canis", species="familiaris", mk="የውሻና"),
    dict(key="fly", am="የቤት ዝንብ", en="housefly", icon=fly_icon, col=C_FLY, genus="Musca", species="domestica",
         mk="የቤት"),
]

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["Genus → ትልቅ ፊደል", "species → ትንሽ ፊደል", "ሁለቱም italic · መልሱ B"]
RECAP_MARKS = ("ጂነስ", "ስፒሺስ", "መልሱ")
WHY_MARKS = ("ኤ ስፒሺሱን", "ሲ ሆሞን", "ዲ ሙስካን")
WRONG = {"A": ("Sapiens", "Familiaris", "Domestica"), "C": ("homo",), "D": ("musca",)}

# subtitles: scientific names in italic (as printed names must be); Genus blue, species orange
_vs.SUB_COLOURS += [(r"\bGenus\b", C_GEN), (r"\bspecies\b", C_SPE), (r"\bitalic\b", C_PRINT), (r"\bunderline\b", C_HAND),
                    # last, so no later pattern looks inside the style attribute it adds
                    (r"\b(Homo|Canis|Musca|homo|musca|[Ss]apiens|[Ff]amiliaris|[Dd]omestica)\b", INK + '" style="italic')]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def it(text, size=40, color=INK, weight=BOLD):
    """italic Latin text: how a scientific name looks in print."""
    return lat(text, size, color=color, weight=weight, slant=ITALIC)


def name_markup(s):
    return re.sub(r"[A-Za-z]+", lambda m: m.group(0) if m.group(0) == "and" else f"<i>{m.group(0)}</i>", s)


def name_text(text, size, color=INK, **kw):
    """an option line with its scientific names in italic ('and' and commas upright). One MarkupText, so the words
    share one baseline; its glyphs (no spaces) still work with the kit's find_word()."""
    return MarkupText(name_markup(text), font=LAT_FONT, font_size=size, color=color, disable_ligatures=True)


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


def pill(content, color, fill=BG, pad=(0.36, 0.24)):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + pad[0], height=content.height + pad[1],
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box))


def tile(ch, col, s=0.62):
    """a letter on a square tile: 'A' = capital letter, 'a' = small letter."""
    sq = RoundedRectangle(corner_radius=0.12 * s, width=s, height=s, fill_color=C_PANEL, fill_opacity=1,
                          stroke_color=col, stroke_width=3)
    ref = lat("A", 60 * s, weight=BOLD)
    t = lat(ch, 60 * s, color=col, weight=BOLD)
    t.move_to(sq)
    if ch.islower():
        t.align_to(ref.move_to(sq), DOWN)
    return VGroup(sq, t)


def book_icon(h=0.5, col="#A78BFA"):
    cover = RoundedRectangle(corner_radius=0.04, width=h * 0.78, height=h, fill_color=col, fill_opacity=1,
                             stroke_color=WHITE, stroke_width=2)
    spine = Rectangle(width=h * 0.12, height=h, fill_color="#6D28D9", fill_opacity=1, stroke_width=0
                      ).align_to(cover, LEFT)
    lines = VGroup(*[Line(LEFT * h * 0.2, RIGHT * h * 0.2, color=WHITE, stroke_width=2).shift(UP * h * dy + RIGHT * h * 0.06)
                     for dy in (0.18, 0.05)])
    return VGroup(cover, spine, lines.move_to(cover).shift(RIGHT * h * 0.05 + UP * h * 0.12))


def pencil_icon(h=0.9, col="#FACC15"):
    body = Rectangle(width=h * 0.16, height=h * 0.72, fill_color=col, fill_opacity=1, stroke_width=0)
    tip = Polygon([-h * 0.08, 0, 0], [h * 0.08, 0, 0], [0, -h * 0.2, 0], fill_color="#FDE68A", fill_opacity=1,
                  stroke_width=0).next_to(body, DOWN, buff=0)
    lead = Polygon([-h * 0.025, -h * 0.13, 0], [h * 0.025, -h * 0.13, 0], [0, -h * 0.2, 0], fill_color="#1F2937",
                   fill_opacity=1, stroke_width=0).move_to(tip.get_bottom() + UP * h * 0.035)
    rub = Rectangle(width=h * 0.16, height=h * 0.1, fill_color="#F472B6", fill_opacity=1, stroke_width=0
                    ).next_to(body, UP, buff=0)
    return VGroup(body, tip, lead, rub).rotate(-0.55)


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q11"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing: onsets relative to the file's floor
    def _ons(self, cid):
        cache = self.__dict__.setdefault("_ons_cache", {})
        if cid not in cache:
            info = self.durs.get(cid)
            p = self.EPISODE / "audio" / info["file"] if info else None
            cache[cid] = phrase_onsets(p) if p is not None and p.exists() else []
        return cache[cid]

    @contextmanager
    def cue(self, cid, subtitle=True):
        with super().cue(cid, subtitle) as c:
            if cid in ("pause", "tt_pause"):      # the 3-2-1 steps on the last three onsets
                o = self._ons(cid)
                if len(o) >= 3:
                    c.onsets = o
            elif cid == "recap":                  # one tick per spoken phrase
                c.onsets = [self.at(c, m, 0.0) for m in RECAP_MARKS]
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

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ question card: names in italic
    def _build_question(self, q, highlight, k):
        orig = _qk.wrap
        opts = set(q["options"].values())

        def wrap_names(text, width, size, maker=lat, **kw):
            return orig(text, width, size, maker=name_text if text in opts else maker, **kw)
        _qk.wrap = wrap_names
        try:
            return super()._build_question(q, highlight, k)
        finally:
            _qk.wrap = orig

    def build_question(self, q, highlight=()):
        card = super().build_question(q, ())
        self.org_words = {o["key"]: self.words(o["en"], o["col"]) for o in ORGS}
        return card

    def words(self, phrase, col=None):
        out = VGroup()
        for line in self.q_stem:
            g = find_word(line, phrase)
            if g is not None:
                out.add(g)
        if not len(out):
            for w in phrase.split():
                for line in self.q_stem:
                    g = find_word(line, w)
                    if g is not None:
                        out.add(g)
                        break
        if col is not None:
            for g in out:
                g.set_color(col)
        return out

    def stem_all(self, phrase):
        """every occurrence of `phrase` in the stem (word by word if it wraps over a line)."""
        hits = [g for line in self.q_stem for g in find_all(line, phrase)]
        if not hits:
            hits = [g for w in phrase.split() for line in self.q_stem for g in find_all(line, w)]
        return hits

    def initial(self, i, word):
        """first letter (glyph) of `word` in option row i."""
        for line in self.opts[i][2]:
            g = find_word(line, word)
            if g is not None:
                return g[0]
        print(f"[q11] WARNING: {word!r} not in option {i}", flush=True)
        return self.opts[i][1]

    def boxes(self, grp, col, buff=0.06, sw=3):
        return VGroup(*[SurroundingRectangle(g, color=col, buff=buff, corner_radius=0.05, stroke_width=sw) for g in grp])

    def letter_marks(self, i, words, col):
        """colour the first letters of `words` in option row i and put a dot under each (a box would clip the small
        italic letters). Returns (dots, animations)."""
        gl = [self.initial(i, w) for w in words]
        dots = VGroup(*[Dot(g.get_bottom() + DOWN * 0.09, radius=0.05, color=col) for g in gl]).set_z_index(11)
        self.marked = VGroup(*gl)
        return dots, [g.animate.set_color(col) for g in gl] + [FadeIn(dots, scale=0.5)]

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)
            r[2].set_color(INK)

    # ------------------------------------------------------------------ hook: Sapiens or sapiens?
    def plate(self, second, size, w, h):
        t = it("Homo " + second, size, INK)      # lat() Text keeps the space as glyph 4: the 2nd word is t[5:]
        fit(t, w - 0.5)
        box = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=DIM, stroke_width=3,
                               fill_color=C_PANEL, fill_opacity=1)
        return VGroup(box, t.move_to(box))

    def beat_hook(self, c):
        icons = VGroup(human_icon(0.9), dog_icon(0.72), fly_icon(0.8)).arrange(RIGHT, buff=0.35)
        title = VGroup(am("ሳይንሳዊ ስም", 52 if PORTRAIT else 58, color=INK, weight=BOLD),
                       lat("· scientific name", 26 if PORTRAIT else 30, color=DIM, weight=BOLD)).arrange(RIGHT, buff=0.25)
        if PORTRAIT:
            icons.move_to([L["cx"], 4.6, 0])
            fit(title, L["max_w"]).move_to([L["cx"], 3.55, 0])
            p1, p2 = self.plate("Sapiens", 58, 6.0, 1.45), self.plate("sapiens", 58, 6.0, 1.45)
            p1.move_to([L["cx"], 2.05, 0])
            p2.move_to([L["cx"], -0.35, 0])
            vs = am("ወይስ", 38, color=C_ACC, weight=BOLD).move_to([L["cx"], 0.85, 0])
            qm = lat("?", 96, color=C_ACC, weight=BOLD).move_to([L["cx"], -1.75, 0])
        else:
            top = VGroup(icons, title).arrange(RIGHT, buff=0.6).move_to([0, 2.75, 0])
            fit(top, L["max_w"])
            p1, p2 = self.plate("Sapiens", 66, 5.3, 1.7), self.plate("sapiens", 66, 5.3, 1.7)
            p1.move_to([-3.5, 0.35, 0])
            p2.move_to([3.5, 0.35, 0])
            vs = am("ወይስ", 44, color=C_ACC, weight=BOLD).move_to([0, 0.35, 0])
            qm = lat("?", 110, color=C_ACC, weight=BOLD).move_to([0, -1.75, 0])
        self.sfx("whoosh", -10)
        self.play(LaggedStart(*[FadeIn(i, scale=0.6) for i in icons], lag_ratio=0.2), FadeIn(title, shift=UP * 0.2),
                  run_time=min(0.8, max(0.4, c.t(0.08))))
        self.play(FadeIn(p1, shift=UP * 0.2), FadeIn(p2, shift=UP * 0.2), run_time=0.45)
        # the second word of both names
        self.until_at(c, "ሁለተኛው", 0.1)
        w2 = VGroup(SurroundingRectangle(p1[1][5:], color=C_ACC, buff=0.1, corner_radius=0.08),
                    SurroundingRectangle(p2[1][5:], color=C_ACC, buff=0.1, corner_radius=0.08))
        self.sfx("pop", -12)
        self.play(Create(w2), run_time=0.4)
        # capital S …
        self.until_at(c, "በትልቅ", 0.1)
        b1 = SurroundingRectangle(p1[1][5], color=WHITE, buff=0.06, corner_radius=0.05, stroke_width=4)
        self.sfx("pop", -12)
        self.play(FadeOut(w2[0]), Create(b1), run_time=0.35)
        # … or small s ?
        self.until_at(c, "ወይስ", 0.1)
        self.play(FadeIn(vs, scale=1.3), run_time=0.3)
        self.until_at(c, "በትንሽ", 0.1)
        b2 = SurroundingRectangle(p2[1][5], color=WHITE, buff=0.06, corner_radius=0.05, stroke_width=4)
        self.sfx("pop", -12)
        self.play(FadeOut(w2[1]), Create(b2), FadeIn(qm, scale=0.4), run_time=max(FPS, min(0.4, c.left(0.4))))
        self.play(Wiggle(qm), run_time=max(FPS, min(0.9, c.left(0.7))))
        self.hook = VGroup(icons, title, p1, p2, vs, qm, b1, b2)
        self.tail(c)

    # ------------------------------------------------------------------ question beats (YouTube)
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=max(1.0, self.at(c, "የሰው") - c.elapsed - 0.05))
        self.org_boxes = VGroup()
        for o in ORGS:
            self.until_at(c, o["mk"], 0.05)
            b = self.boxes(self.org_words[o["key"]], o["col"])
            self.org_boxes.add(b)
            self.sfx("pop", -14)
            self.play(Create(b), run_time=0.3)
        self.until_at(c, "ሳይንሳዊ", 0.1)
        sci = self.stem_all("scientific names")
        if sci:
            self.play(Circumscribe(VGroup(sci[0]), color=C_ACC, buff=0.05), run_time=max(FPS, min(0.8, c.left(0.5))))
        self.tail(c)

    def beat_q2(self, c):
        sci = self.stem_all("scientific names")
        b = self.boxes(sci[-1:], C_ACC) if sci else VGroup()
        self.sfx("pop", -12)
        self.play(Create(b), run_time=0.4)
        self.until_at(c, "በቅደም", 0.15)
        resp = self.stem_all("respectively")
        rb = self.boxes(resp, C_ACC)
        self.sfx("pop", -12)
        self.play(Create(rb), run_time=0.35)
        self.play(LaggedStart(*[Indicate(x, color=WHITE, scale_factor=1) for x in self.org_boxes], lag_ratio=0.45),
                  run_time=0.9)
        self.play(Wiggle(rb), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.q_marks = VGroup(b, rb, self.org_boxes)
        self.tail(c)

    def show_opts(self, c, items):
        prev = getattr(self, "opt_boxes", None)      # the last option's letter dots (from opts1) fade with its colours
        for i, mk, focus, words in items:
            self.until_at(c, mk, 0.05)
            row = self.opts[i]
            for j in range(len(self.opts)):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            anims = [FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4)]
            if prev is not None:
                anims += [FadeOut(prev), self.marked.animate.set_color(INK)]
            self.sfx("pop", -14)
            self.play(*anims, run_time=0.35)
            if prev is not None:
                self.remove(prev)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.35)
            if focus is None:
                c.until(c.elapsed + 0.2)
            else:
                self.until_at(c, focus, 0.1)
            dots, anims = self.letter_marks(i, words, C_ACC)
            self.play(*anims, run_time=max(FPS, min(0.5, c.left(0.4))))
            prev = dots
        self.opt_boxes = prev
        self.wait(max(FPS, c.left(0.3)))

    # ------------------------------------------------------------------ trap: option A
    def beat_trap(self, c):
        o = self.opts
        if getattr(self, "opt_boxes", None) is not None:
            self.play(FadeOut(self.opt_boxes), self.marked.animate.set_color(INK), run_time=0.2)
            self.remove(self.opt_boxes)
        for r in o:
            r[0].set_stroke(DIM, width=2.5)
        self.play(*[o[j].animate.set_opacity(0.4) for j in (1, 2, 3)], o[0][0].animate.set_stroke(C_ACC, width=5),
                  run_time=0.4)
        self.until_at(c, "ስም ስለሆነ", 0.15)
        l1 = am("ስም ስለሆነ …", 30, color=DIM, weight=BOLD)
        aa = lat("Addis Ababa", 40, color=INK, weight=BOLD)
        hs = it("Homo Sapiens", 44, C_ACC)
        qm = lat("?", 52, color=C_ACC, weight=BOLD)
        l2 = VGroup(aa, mtx(r"\Rightarrow", INK, 46), hs, qm).arrange(RIGHT, buff=0.3)
        content = VGroup(l1, l2).arrange(DOWN, buff=0.22)
        st = self.q_stem
        panel = RoundedRectangle(corner_radius=0.2, width=max(st.width + 0.2, content.width + 0.8),
                                 height=max(st.height + 0.16, content.height + 0.45), stroke_color=C_ACC, stroke_width=3,
                                 fill_color=BG, fill_opacity=1).move_to(st).set_z_index(12)
        content.move_to(panel).set_z_index(13)
        self.sfx("pop", -10)
        self.play(FadeIn(panel), FadeIn(content, shift=UP * 0.15), run_time=0.45)
        self.until_at(c, "ሁለቱም", 0.1)
        caps = VGroup(aa[0], aa[6], hs[0], hs[5])        # spaces are glyphs in lat() Text
        cb = self.boxes(caps, C_ACC, buff=0.04, sw=3).set_z_index(14)
        dots, anims = self.letter_marks(0, WRONG["A"], C_ACC)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[Create(b) for b in cb], lag_ratio=0.15), *anims, run_time=0.9)
        self.play(Wiggle(qm), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ binomial nomenclature (16:9)
    def beat_binomial(self, c):
        head = VGroup(am("ሳይንሳዊ ስም", 46, color=INK, weight=BOLD), lat("· scientific name", 28, color=DIM, weight=BOLD)
                      ).arrange(RIGHT, buff=0.25).move_to([0, 3.2, 0])
        ex = it("Homo sapiens", 96, INK).move_to([-0.9, 1.9, 0])
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(FadeIn(ex, shift=UP * 0.2), run_time=0.5)
        n = ValueTracker(0)
        ro = self.readout("", n, "", decimals=0, color=C_ACC, size=60)
        cnt = VGroup(am("ቃላት", 32, color=C_ACC, weight=BOLD), ro).arrange(RIGHT, buff=0.2)
        cnt.next_to(ex, RIGHT, buff=0.6)
        self.until_at(c, "ሁለት ቃላት", 0.2)
        self.frozen(ro, FadeIn(cnt), run_time=0.25)
        yb = ex.get_bottom()[1]
        for k, p in enumerate((ex[:4], ex[5:])):      # glyph 4 is the space
            br = Brace(Line([p.get_left()[0], yb, 0], [p.get_right()[0], yb, 0]), DOWN, buff=0.1, color=DIM)
            num = VGroup(Circle(radius=0.28, stroke_color=INK, stroke_width=3, fill_color=C_PANEL, fill_opacity=1),
                         lat(str(k + 1), 30, color=INK, weight=BOLD))
            num[1].move_to(num[0])
            num.next_to(br, DOWN, buff=0.1)
            self.sfx("pop", -12)
            self.play(GrowFromCenter(br), FadeIn(num, scale=0.5), n.animate.set_value(k + 1), run_time=0.45)
        self.until_at(c, "ይህን", 0.1)
        term = lat("Binomial nomenclature", 50, color=INK, weight=BOLD).move_to([0, -0.4, 0])
        term[0:2].set_color(C_ACC)
        term[9:14].set_color(C_ACCENT)     # "nomen" (glyph 8 is the space)
        chips = VGroup(pill(lat("bi = 2", 28, color=C_ACC, weight=BOLD), C_ACC),
                       pill(am("nomen = ስም", 28, color=C_ACCENT, weight=BOLD), C_ACCENT)).arrange(RIGHT, buff=0.5)
        chips.next_to(term, DOWN, buff=0.22)
        self.sfx("whoosh", -12)
        self.play(Write(term), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.15) for x in chips], lag_ratio=0.3), run_time=0.6)
        self.until_at(c, "ካርለስ", 0.15)
        lin = pill(VGroup(book_icon(0.5), lat("Carolus Linnaeus", 32, color=INK, weight=BOLD),
                          lat("(1707–1778)", 24, color=DIM)).arrange(RIGHT, buff=0.25), C_ACCENT)
        lin.move_to([0, -2.0, 0])
        self.sfx("pop", -10)
        self.play(FadeIn(lin, shift=UP * 0.2), run_time=0.45)
        self.play(Circumscribe(lin, color=C_ACCENT, buff=0.05), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the names table (genus / species)
    def geom(self):
        if PORTRAIT:
            return dict(hy=4.75, ly=3.95, ys=(2.9, 1.35, -0.2), ix=-2.85, gx=-1.02, gw=2.1, sx=1.52, sw=2.72, rh=1.3,
                        wsz=40, isz=0.78, hsz=38, chip_y=(-1.35, -2.1), chip_x=(L["cx"], L["cx"]))
        return dict(hy=3.35, ly=2.55, ys=(1.6, 0.2, -1.2), ix=-5.75, gx=-1.0, gw=3.5, sx=3.55, sw=4.4, rh=1.25,
                    wsz=54, isz=0.95, hsz=44, chip_y=(-2.15, -2.15), chip_x=(-1.0, 3.55))

    def build_table(self):
        g = self.geom()
        head = VGroup(am("ሳይንሳዊ ስም", g["hsz"], color=INK, weight=BOLD), mtx("=", INK, g["hsz"] + 4),
                      lat("Genus", g["hsz"] - 4, color=C_GEN, weight=BOLD), mtx("+", INK, g["hsz"] + 4),
                      lat("species", g["hsz"] - 4, color=DIM, weight=BOLD)).arrange(RIGHT, buff=0.2)
        fit(head, L["max_w"]).move_to([L["cx"], g["hy"], 0])
        rows, slots_g, slots_s = VGroup(), VGroup(), VGroup()
        for o, y in zip(ORGS, g["ys"]):
            ic = o["icon"](g["isz"])
            if PORTRAIT:
                ic.move_to([g["ix"], y + 0.17, 0])
                lab = am(o["am"], 20, color=o["col"], weight=BOLD).next_to(ic, DOWN, buff=0.08).set_x(g["ix"])
            else:
                ic.move_to([g["ix"], y, 0])
                lab = VGroup(am(o["am"], 28, color=o["col"], weight=BOLD), lat(o["en"], 20, color=DIM)
                             ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                lab.move_to([-4.1, y, 0]).align_to(RIGHT * -4.85, LEFT)
            sg = RoundedRectangle(corner_radius=0.14, width=g["gw"], height=g["rh"] - 0.28, stroke_color=DIM,
                                  stroke_width=2.5, fill_color=C_PANEL, fill_opacity=1).move_to([g["gx"], y, 0])
            ss = RoundedRectangle(corner_radius=0.14, width=g["sw"], height=g["rh"] - 0.28, stroke_color=DIM,
                                  stroke_width=2.5, fill_color=C_PANEL, fill_opacity=1).move_to([g["sx"], y, 0])
            rows.add(VGroup(ic, lab))
            slots_g.add(sg)
            slots_s.add(ss)
        lg = lat("① Genus", 30 if PORTRAIT else 34, color=C_GEN, weight=BOLD).move_to([g["gx"], g["ly"], 0])
        ls = lat("② species", 30 if PORTRAIT else 34, color=C_SPE, weight=BOLD).move_to([g["sx"], g["ly"], 0])
        self.tbl = dict(g=g, head=head, rows=rows, sg=slots_g, ss=slots_s, lg=lg, ls=ls)
        return self.tbl

    def flip_pair(self, before, after, slot, size, col_a):
        """two renderings of one word (case changed) on the same baseline, centred in `slot`, same type size."""
        a, b = it(before, size, DIM), it(after, size, col_a)
        k = min(1.0, (slot.width - 0.3) / max(a.width, b.width))
        a.scale(k).move_to(slot)
        b.scale(k).set_x(slot.get_x())
        b.shift(UP * (a[-1].get_y() - b[-1].get_y()))     # same last glyph in both: exact baseline match
        return a, b

    def rule_chip(self, ch, col, text, k):
        g = self.tbl["g"]
        sz = 24 if PORTRAIT else 26
        chip = pill(VGroup(tile(ch, col, 0.5), am(text, sz, color=col, weight=BOLD)).arrange(RIGHT, buff=0.2), col)
        return chip.move_to([g["chip_x"][k], g["chip_y"][k], 0])

    def beat_genus(self, c):
        t = self.build_table()
        g = t["g"]
        self.play(FadeIn(t["head"], shift=DOWN * 0.2), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(VGroup(r, a, b), shift=RIGHT * 0.2) for r, a, b in zip(t["rows"], t["sg"], t["ss"])],
                              lag_ratio=0.25), run_time=max(0.5, min(1.0, self.at(c, "ጂነስ") - c.elapsed - 0.1)))
        self.until_at(c, "ጂነስ", 0.05)
        pairs = [self.flip_pair(o["genus"].lower(), o["genus"], s, g["wsz"], C_GEN) for o, s in zip(ORGS, t["sg"])]
        self.sfx("pop", -12)
        self.play(FadeIn(t["lg"], shift=DOWN * 0.15), *[s.animate.set_stroke(C_GEN, width=3.5) for s in t["sg"]],
                  *[FadeIn(a) for a, _ in pairs], run_time=0.4)
        self.until_at(c, "ሁልጊዜ", 0.05)
        self.sfx("whoosh", -14)
        self.play(*[Transform(a, b) for a, b in pairs], run_time=0.6)
        caps = self.boxes([a[0] for a, _ in pairs], C_GEN, buff=0.05, sw=3)
        chip = self.rule_chip("A", C_GEN, "ሁልጊዜ ትልቅ ፊደል", 0)
        self.sfx("ding", -14)
        self.play(LaggedStart(*[Create(b) for b in caps], lag_ratio=0.2), FadeIn(chip, shift=UP * 0.15), run_time=0.6)
        self.play(Circumscribe(t["lg"], color=C_GEN, buff=0.06), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.genus_words = VGroup(*[a for a, _ in pairs])
        self.genus_extra = VGroup(caps, chip)
        self.tail(c)

    def beat_species(self, c):
        t = self.tbl
        g = t["g"]
        self.play(FadeIn(t["ls"], shift=DOWN * 0.15), t["head"][4].animate.set_color(C_SPE),
                  *[s.animate.set_stroke(C_SPE, width=3.5) for s in t["ss"]], FadeOut(self.genus_extra[0]),
                  run_time=0.4)
        self.remove(self.genus_extra[0])
        self.until_at(c, "ስፒሺስ", 0.05)
        pairs = [self.flip_pair(o["species"].capitalize(), o["species"], s, g["wsz"], C_SPE) for o, s in zip(ORGS, t["ss"])]
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.1) for a, _ in pairs], lag_ratio=0.2), run_time=0.5)
        self.until_at(c, "ሙሉ", 0.05)
        self.sfx("whoosh", -14)
        self.play(*[Transform(a, b) for a, b in pairs], run_time=0.6)
        under = VGroup(*[Line(a.get_corner(DL) + DOWN * 0.08, a.get_corner(DR) + DOWN * 0.08, color=C_SPE, stroke_width=4)
                         for a, _ in pairs])
        chip = self.rule_chip("a", C_SPE, "ሙሉ በሙሉ ትንሽ ፊደል", 1)
        self.sfx("ding", -14)
        self.play(LaggedStart(*[Create(u) for u in under], lag_ratio=0.2), FadeIn(chip, shift=UP * 0.15), run_time=0.6)
        self.play(Circumscribe(t["ls"], color=C_SPE, buff=0.06), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ print → italic · hand → underline (16:9)
    def beat_italic(self, c):
        lp, rp = np.array([-3.45, 0.3, 0]), np.array([3.45, 0.3, 0])
        pl = RoundedRectangle(corner_radius=0.25, width=6.5, height=4.9, stroke_color=C_PRINT, stroke_width=3,
                              fill_color=C_PANEL, fill_opacity=1).move_to(lp)
        pr = pl.copy().set_stroke(C_HAND).move_to(rp)
        tl = VGroup(am("በታተመ ጽሑፍ", 32, color=C_PRINT, weight=BOLD), lat("· print", 24, color=DIM, weight=BOLD)
                    ).arrange(RIGHT, buff=0.2).next_to(pl.get_top(), DOWN, buff=0.3)
        tr = VGroup(am("በእጅ ሲጻፍ", 32, color=C_HAND, weight=BOLD), lat("· by hand", 24, color=DIM, weight=BOLD)
                    ).arrange(RIGHT, buff=0.2).next_to(pr.get_top(), DOWN, buff=0.3)
        up = lat("Homo sapiens", 60, color=INK, weight=BOLD).move_to(lp + UP * 0.75)
        itv = it("Homo sapiens", 60, INK).move_to(lp + UP * 0.75)
        for m in (up, itv):
            m[:4].set_color(C_GEN)
            m[5:].set_color(C_SPE)
        itv.shift(UP * (up[-1].get_y() - itv[-1].get_y()))
        self.play(FadeIn(pl), FadeIn(tl, shift=DOWN * 0.1), FadeIn(up), run_time=c.t(0.07))
        self.until_at(c, "ያጋደሉ", 0.1)
        self.sfx("whoosh", -12)
        self.play(Transform(up, itv), run_time=0.6)
        tag = pill(VGroup(it("italic", 30, C_PRINT), am("= ያጋደሉ ፊደላት", 24, color=C_PRINT, weight=BOLD)
                          ).arrange(RIGHT, buff=0.2), C_PRINT).next_to(up, DOWN, buff=0.3)
        more = VGroup(it("Canis familiaris", 34, INK), it("Musca domestica", 34, INK)).arrange(DOWN, buff=0.2)
        more.next_to(tag, DOWN, buff=0.3)
        self.play(FadeIn(tag, shift=UP * 0.15), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in more], lag_ratio=0.3),
                  run_time=max(FPS, min(0.8, self.at(c, "በእጅ") - c.elapsed - 0.1)))
        # by hand: a notebook line, each word underlined on its own
        self.until_at(c, "በእጅ", 0.1)
        rules = VGroup(*[Line(rp + LEFT * 2.8 + UP * y, rp + RIGHT * 2.8 + UP * y, color="#334155", stroke_width=2)
                         for y in (1.15, -0.45, -1.6)])
        hand = lat("Homo sapiens", 58, color=INK).move_to(rp + UP * 0.45)
        pen = pencil_icon(0.9).next_to(hand, RIGHT, buff=0.22).shift(DOWN * 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(pr), FadeIn(tr, shift=DOWN * 0.1), Create(rules), run_time=0.4)
        self.play(Write(hand), FadeIn(pen), run_time=max(FPS, min(0.9, self.at(c, "ከስሩ") - c.elapsed - 0.1)))
        self.until_at(c, "ከስሩ", 0.1)
        y = hand.get_bottom()[1] - 0.1
        u1 = Line([hand[0].get_left()[0] - 0.03, y, 0], [hand[3].get_right()[0] + 0.03, y, 0], color=C_HAND, stroke_width=6)
        u2 = Line([hand[5].get_left()[0] - 0.03, y, 0], [hand[-1].get_right()[0] + 0.03, y, 0], color=C_HAND, stroke_width=6)
        self.sfx("whoosh", -14)
        self.play(Create(u1), pen.animate.move_to([u1.get_end()[0] + 0.25, y + 0.25, 0]), run_time=0.45)
        self.play(Create(u2), pen.animate.move_to([u2.get_end()[0] + 0.25, y + 0.25, 0]), run_time=0.45)
        note = pill(am("እያንዳንዱ ቃል ለየብቻ ይሰመራል", 24, color=C_HAND, weight=BOLD), C_HAND)
        note.move_to(rp + DOWN * 1.05)
        self.play(FadeIn(note, shift=UP * 0.15), run_time=max(FPS, min(0.4, c.left(0.4))))
        self.tail(c)

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = o[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        sz = 22 if PORTRAIT else 24
        big = 30 if PORTRAIT else 34
        arrow = lambda: mtx(r"\rightarrow", INK, 34)  # noqa: E731
        chips = {
            "A": [lat("species", sz, color=C_SPE, weight=BOLD), it("S", big, C_BAD), arrow(), it("s", big, C_SPE)],
            "C": [lat("Genus", sz, color=C_GEN, weight=BOLD), it("h", big, C_BAD), arrow(), it("H", big, C_GEN)],
            "D": [lat("Genus", sz, color=C_GEN, weight=BOLD), it("m", big, C_BAD), arrow(), it("M", big, C_GEN)],
        }
        for n, L_ in enumerate(("A", "C", "D")):
            i = "ABCD".index(L_)
            c.until(c.onset(n, 0.1 + 0.3 * n) - 0.05)
            chip = self.row_chip(i, chips[L_], C_BAD)
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(1), FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
            dots, anims = self.letter_marks(i, WRONG[L_], C_BAD)
            self.play(*anims, run_time=0.3)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tip cards
    def rule_row(self, ch, col, word, am_txt, ex, sz=34):
        return VGroup(tile(ch, col, 0.62), lat(word, sz, color=col, weight=BOLD), mtx(r"\rightarrow", INK, 38),
                      am(am_txt, sz, color=INK, weight=BOLD), it(ex, sz + 4, col)).arrange(RIGHT, buff=0.25)

    def example_both(self, size=40):
        pr = it("Homo sapiens", size, INK)
        pr[:4].set_color(C_GEN)
        pr[5:].set_color(C_SPE)
        hd = lat("Homo sapiens", size - 4, color=INK)
        y = hd.get_bottom()[1] - 0.08
        u = VGroup(Line([hd[0].get_left()[0], y, 0], [hd[3].get_right()[0], y, 0], color=C_HAND, stroke_width=4),
                   Line([hd[5].get_left()[0], y, 0], [hd[-1].get_right()[0], y, 0], color=C_HAND, stroke_width=4))
        return VGroup(lat("print:", 24, color=C_PRINT, weight=BOLD), pr, am("· በእጅ፦", 24, color=C_HAND, weight=BOLD),
                      VGroup(hd, u)).arrange(RIGHT, buff=0.22)

    def beat_tip(self, c):
        r1 = self.rule_row("A", C_GEN, "Genus", "ትልቅ ፊደል", "Homo")
        r2 = self.rule_row("a", C_SPE, "species", "ትንሽ ፊደል", "sapiens")
        r3 = self.example_both(40)
        g = self.card("የፈተና ምክር", [r1, r2, r3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        for k, mk in ((1, "ጂነስ"), (2, "ስፒሺስ"), (3, "ይህን")):
            self.until_at(c, mk, 0.15)
            self.sfx("pop", -12)
            self.play(FadeIn(content[k], shift=UP * 0.15), run_time=0.4)
        self.play(Circumscribe(VGroup(content[1], content[2]), color=C_ACC, buff=0.1),
                  run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        ex = it("Homo sapiens", 60, INK)
        ex[:4].set_color(C_GEN)
        ex[5:].set_color(C_SPE)
        r1 = self.rule_row("A", C_GEN, "Genus", "ትልቅ", "Homo", sz=32)
        r2 = self.rule_row("a", C_SPE, "species", "ትንሽ", "sapiens", sz=32)
        g = self.card("አስታውሱ", [ex, r1, r2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), FadeIn(content[1]), run_time=c.t(0.18))
        for k, mk in ((2, "ጂነስ"), (3, "ስፒሺስ")):
            self.until_at(c, mk, 0.15)
            self.sfx("pop", -12)
            self.play(FadeIn(content[k], shift=UP * 0.15), run_time=0.35)
        self.play(Circumscribe(content[1], color=C_ACC, buff=0.08), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c, frac=0.6)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts1", subtitle=False) as c:
            self.drop(self.q_marks, rt=0.2)
            self.show_opts(c, ((0, "ኤ፣", "ሁሉም", ("Homo", "Sapiens", "Canis", "Familiaris", "Musca", "Domestica")),
                               (1, "ቢ፣", "የመጀመሪያው", ("Homo", "Canis", "Musca"))))
        with self.cue("opts2", subtitle=False) as c:
            self.show_opts(c, ((2, "ሲ፣", None, ("homo",)), (3, "ዲ፣", "ሙስካ", ("musca",))))
        with self.cue("pause") as c:
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("binomial") as c:
            self.clear(c.t(0.04))
            self.beat_binomial(c)
        with self.cue("genus") as c:
            self.clear(c.t(0.04))
            self.beat_genus(c)
        with self.cue("species") as c:
            self.beat_species(c)
        with self.cue("italic") as c:
            self.clear(c.t(0.04))
            self.beat_italic(c)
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
            self.beat_next(c, 12, "Gymnosperm እና Angiosperm ምሳሌዎች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q11):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            resp = self.stem_all("respectively")
            b = self.boxes(resp, C_ACC)
            self.play(Create(b), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("genus") as c:
            self.clear(c.t(0.04))
            self.beat_genus(c)
        with self.cue("species") as c:
            self.beat_species(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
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
