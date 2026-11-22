"""Shared episode kit for the exam-question series.

Everything that is the same in every episode lives here, so a new question only
needs its own physics "lab" animation:

    question card (exact exam wording, English) · reading each option · 3-2-1 pause ·
    ✓ / ✗ marks · answer reveal (works for "which is NOT true" questions too) ·
    key-idea card · exam tip · "next question" card (series continuity) · outro

Import this module FIRST in an episode's scenes.py: it sets the 9:16 frame when
ASPECT=9:16, before any mobject is built.
"""
import os
import re

from manim import *  # noqa: F401,F403

PORTRAIT = os.environ.get("ASPECT") == "9:16"
if PORTRAIT:
    if config.pixel_height <= config.pixel_width:   # respect a portrait -r (e.g. drafts at 540,960); else full HD
        config.pixel_width, config.pixel_height = 1080, 1920
    config.frame_height, config.frame_width = 14.222, 8.0

from voicesync import (AM_FONT, BG, C_ACC, C_ACCENT, C_BAD, C_GOOD, C_VEL, C_VX, C_VY,  # noqa: E402,F401
                       DIM, INK, VoiceScene, am)

LAT_FONT = "Noto Sans"
C_CARD = "#1B2130"
C_PANEL = "#151A24"

# safe-zone aware layout -------------------------------------------------------
if PORTRAIT:   # TikTok/Shorts: keep inside x∈[-3.5, 2.9], y∈[-3.5, 5.3]
    L = dict(cx=-0.3, max_w=6.4, title=58, body=32, opt=27, top=5.0, sub_top=-2.5)
else:          # YouTube 16:9
    L = dict(cx=0.0, max_w=12.6, title=66, body=38, opt=29, top=3.55, sub_top=-2.95)


# LaTeX text with inline maths ------------------------------------------------------------------------------------
_CHEM = re.compile(r"\$([A-Z](?=[A-Za-z0-9_{}()^+\-]*[a-z0-9_])[A-Za-z0-9_{}()^+\-]*)\$")   # needs a lowercase, digit or _ (so $A$, $B$ stay maths)   # $HNO_3$, $V_2O_5$, $SO_4^{2-}$: formula-only maths spans


def upright_chem(s):
    """Typeset formula-only $…$ spans upright ($HNO_3$ → \\mathrm{HNO_3}): chemistry is written in roman, not italic."""
    return _CHEM.sub(lambda m: "$\\mathrm{" + m.group(1) + "}$", s)


def tex_line(s, size, color=INK, bold=True, hl=(), hl_color=C_ACC):
    """One line of sans-serif LaTeX text with $inline maths$. Phrases in `hl` are coloured and collected in `.hl`."""
    import re
    s = upright_chem(s)
    pre = r"\sffamily\bfseries\boldmath " if bold else r"\sffamily "
    keys = [h.replace(" ", "~") for h in hl]
    for h, k in zip(hl, keys):   # tex_line may be called directly with spaced phrases (texwrap pre-converts them)
        s = s.replace(h, k)
    parts = [p for p in (re.split("(" + "|".join(map(re.escape, keys)) + ")", s) if keys else [s]) if p]
    # TeX swallows a space right after the \boldmath prefix command, so a part that starts with a space
    # ("Factor~Theorem" + " is …") would run into the previous word: make that space explicit.
    texed = [pre + ("\\ " + p.lstrip(" ") if i and p.startswith(" ") else p) for i, p in enumerate(parts)]
    m = Tex(*texed, font_size=size, color=color)
    for i, p in enumerate(parts):
        if p in keys:
            m[i].set_color(hl_color)
    m.hl = VGroup(*[m[i] for i, p in enumerate(parts) if p in keys])
    return m


def texwrap(text, width, size, color=INK, bold=True, hl=(), hl_color=C_ACC, line_buff=0.13):
    """Greedy word wrap for text with $inline maths$ (maths spans never break). Lines are tex_line()s; `.hl` holds
    the highlighted phrases across all lines (a highlighted phrase never breaks either)."""
    import re
    for h in hl:
        text = text.replace(h, h.replace(" ", "~"))
    toks = []
    for part in re.split(r"(\$.+?\$)", text):
        toks += [part] if part.startswith("$") else part.split()
    lines, cur = [], ""
    for t in toks:
        glue = "" if (cur == "" or t[0] in ",.;:?!)]") else " "   # ")": "$O = 8$ )" read as a stray space
        trial = cur + glue + t
        if cur and t[0] not in ",.;:?!)]" and tex_line(trial, size, bold=bold).width > width:   # never strand punctuation
            lines.append(cur)
            cur = t
        else:
            cur = trial
    lines.append(cur)
    g = VGroup(*[tex_line(ln, size, color, bold, hl, hl_color) for ln in lines]).arrange(DOWN, aligned_edge=LEFT, buff=line_buff)
    if g.width > width:   # one unbreakable maths span wider than the box: shrink rather than overflow
        g.scale_to_fit_width(width)
    g.hl = VGroup(*[ln.hl for ln in g])
    return g


def fit(m, w=None):
    w = w or L["max_w"]
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def lat(text, size=30, color=INK, weight=NORMAL, **kw):
    # ligatures off: Pango otherwise merges fi/fl/ff into one glyph and find_word() highlights drift
    kw.setdefault("disable_ligatures", True)
    return Text(text, font=LAT_FONT, font_size=size, color=color, weight=weight, **kw)


def _units(text):
    """Words, with lone punctuation (':' '=' '—' '→' '::') glued to both neighbours so a line never ends or starts
    with it ("______ : Computer" stays together)."""
    words = text.split()
    out = []
    i = 0
    while i < len(words):
        w = words[i]
        if len(w) <= 2 and not any(ch.isalnum() for ch in w) and out and i + 1 < len(words):
            out[-1] = out[-1] + " " + w + " " + words[i + 1]
            i += 2
            continue
        out.append(w)
        i += 1
    return out


def wrap(text, width, size, maker=lat, color=INK, line_buff=0.12, break_at=None, **kw):
    """Greedy word wrap measured with real glyph widths; returns a left-aligned VGroup of lines.
    break_at: e.g. ";" — if the text needs more than one line, break after that character first (each part is then
    wrapped on its own), so analogies like "PHYSICIAN: HOSPITAL; ____ : School" split at the semicolon."""
    if break_at and break_at + " " in text and maker(text, size, **kw).width > width:
        head, tail = text.split(break_at + " ", 1)
        a = wrap(head + break_at, width, size, maker, color, line_buff, None, **kw)
        b = wrap(tail, width, size, maker, color, line_buff, break_at, **kw)
        return VGroup(*a, *b).arrange(DOWN, aligned_edge=LEFT, buff=line_buff)
    words, lines, cur = _units(text), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if cur and maker(trial, size, **kw).width > width:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    lines.append(cur)
    out = VGroup()
    for s in lines:
        m = maker(s, size, color=color, **kw)
        m.src = s          # Text.text drops spaces; keep the original line for word lookups
        out.add(m)
    return out.arrange(DOWN, aligned_edge=LEFT, buff=line_buff)


def find_word(line, word):
    """glyph slice of `word` (may contain spaces) inside a wrapped line, matched on word boundaries; None if absent."""
    src = getattr(line, "src", line.text)
    i = src.find(word)
    while i >= 0:
        before = src[i - 1] if i > 0 else " "
        after = src[i + len(word)] if i + len(word) < len(src) else " "
        if not before.isalpha() and not after.isalpha():
            if len(line.submobjects) == len(src):   # ligature-free Text: one submobject per character, spaces included
                return line[i:i + len(word)]
            k = len(src[:i].replace(" ", ""))
            return line[k:k + len(word.replace(" ", ""))]
        i = src.find(word, i + 1)
    return None


def find_all(line, word):
    """Every word-boundary match of `word` in a wrapped line (find_word returns only the first)."""
    src = getattr(line, "src", line.text)
    out, i = VGroup(), src.find(word)
    ligfree = len(line.submobjects) == len(src)
    while i >= 0:
        before = src[i - 1] if i > 0 else " "
        after = src[i + len(word)] if i + len(word) < len(src) else " "
        if not before.isalpha() and not after.isalpha():
            if ligfree:
                out.add(line[i:i + len(word)])
            else:
                k = len(src[:i].replace(" ", ""))
                out.add(line[k:k + len(word.replace(" ", ""))])
        i = src.find(word, i + 1)
    return out


def check_mark(color=C_GOOD, r=0.26):
    disc = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    tick = VMobject(stroke_color=WHITE, stroke_width=7).set_points_as_corners(
        [LEFT * 0.45 * r + UP * 0.03, DOWN * 0.38 * r, RIGHT * 0.6 * r + UP * 0.6 * r]).move_to(disc)
    return VGroup(disc, tick)


def x_mark(color=C_BAD, r=0.26):
    disc = Circle(radius=r, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    d = 0.42 * r
    x = VGroup(Line(UL * d, DR * d, stroke_width=7, color=WHITE), Line(UR * d, DL * d, stroke_width=7, color=WHITE)).move_to(disc)
    return VGroup(disc, x)


class QAScene(VoiceScene):
    def __setattr__(self, name, value):
        # catch `self.card = ...` style mistakes that silently replace a kit method (cost Biology Q3 a render)
        if not name.startswith("_") and not callable(value):
            for klass in type(self).__mro__:
                if klass.__name__ in ("QAScene", "VoiceScene") and callable(klass.__dict__.get(name)):
                    print(f"[qa_kit] WARNING: self.{name} = ... shadows the kit method {klass.__name__}.{name}(); "
                          f"rename your attribute", flush=True)
                    break
        super().__setattr__(name, value)

    PORTRAIT = PORTRAIT
    SUB_SIZE = 34 if PORTRAIT else 30
    BADGE = "EUEE · Physics"          # e.g. "EUEE 2018 E.C. · Physics · Version 1 · Q1"
    CHANNEL = "ፊዚክስ በዓይን"                       # 2018 physics episodes; 2017 series set CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Physics you can SEE · EUEE / ESSLCE prep"

    def sub_anchor(self):
        return DOWN * 3.15 if PORTRAIT else DOWN * (config.frame_height / 2 - 0.55)

    # ------------------------------------------------------------------ helpers
    def clear(self, rt=0.5, keep=()):
        mobs = [m for m in self.mobjects if m not in keep and m is not self._sub]
        for m in mobs:
            m.suspend_updating()
        # always_redraw objects that are currently empty (e.g. an arrow switched off) can't FadeOut: just remove them
        empty = [m for m in mobs if not any(x.has_points() for x in m.get_family())]
        mobs = [m for m in mobs if m not in empty]
        self.remove(*empty)
        # always_redraw / updater-driven objects can crash FadeOut (the redraw rebuilds them mid-fade): fade a frozen
        # snapshot instead and drop the live object at once
        live = [m for m in mobs if any(x.updaters for x in m.get_family())]
        snaps = []
        for m in live:
            try:
                c = m.copy()
                c.clear_updaters()
                snaps.append(c)
            except Exception:
                pass
        self.remove(*live)
        mobs = [m for m in mobs if m not in live] + snaps
        self.add(*snaps)
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)
        for m in mobs:
            self.remove(m)

    def readout(self, label, tracker, unit="", decimals=1, color=INK, size=None, z=20):
        """Live number display '<label> = 12.3 unit' bound to a ValueTracker. The digits keep z-index `z` on every
        update (DecimalNumber.set_value rebuilds its glyphs at z 0, which hides them behind boxes otherwise)."""
        size = size or (L["body"] - 6)
        lab = MathTex(label + "=", font_size=size, color=color) if label else VGroup()
        num = DecimalNumber(tracker.get_value(), num_decimal_places=decimals, font_size=size, color=color)
        uni = lat(unit, size * 0.8, color=color) if unit else VGroup()
        ubuff = 0.03 if unit[:1] in ("°", "%", "′", "″") else 0.12   # "90°", "40%": no gap before the sign
        g = VGroup(lab, num, uni).arrange(RIGHT, buff=0.12)
        if unit:
            uni.next_to(num, RIGHT, buff=ubuff)

        def upd(m):
            m.set_value(tracker.get_value())
            if label:
                m.next_to(lab, RIGHT, buff=0.12)
            m.set_z_index(z)
            for sub in m.get_family():
                sub.set_z_index(z)
        num.add_updater(upd)
        if unit:
            sup = unit[:1] in ("°", "′", "″")

            def uupd(m):
                m.next_to(num, RIGHT, buff=ubuff)
                if sup:
                    m.align_to(num, UP)
            uni.add_updater(uupd)
        g.set_z_index(z)
        return g

    def drop(self, *mobs, rt=0.4):
        """Fade out and truly remove `mobs`, including any wrapper group left on stage by LaggedStart /
        AnimationGroup / VGroup(...) that only holds these mobjects (otherwise they reappear later)."""
        mobs = [m for m in mobs if m is not None]
        if not mobs:
            return
        gone = set()
        for m in mobs:
            gone.update(id(x) for x in m.get_family())
        for m in mobs:
            m.suspend_updating()
        visible = [m for m in mobs if any(x.has_points() for x in m.get_family())]
        if rt > 0 and visible:
            self.play(*[FadeOut(m) for m in visible], run_time=rt)
        self.remove(*mobs)
        for top in list(self.mobjects):   # wrappers whose whole content was dropped
            fam = top.get_family()[1:]
            if fam and all(id(x) in gone or not x.has_points() for x in fam) and any(id(x) in gone for x in fam):
                self.remove(top)

    def frozen(self, mob, *anims, **kw):
        mob.suspend_updating()
        self.play(*anims, **kw)
        mob.resume_updating()

    def badge(self, text, color=C_ACCENT, size=24):
        t = lat(text, size, color=BG, weight=BOLD)
        return VGroup(RoundedRectangle(corner_radius=0.16, width=t.width + 0.5, height=t.height + 0.3,
                                       fill_color=color, fill_opacity=1, stroke_width=0), t)

    # ------------------------------------------------------------------ brand / hook
    def build_brand(self):
        ring = Circle(radius=0.55, color=C_ACCENT, stroke_width=6)
        arc = ParametricFunction(lambda s: np.array([s, 1.6 * (0.25 - s * s), 0]), t_range=[-0.45, 0.45],
                                 color=C_ACC, stroke_width=5).move_to(ring)
        logo = VGroup(ring, arc, Dot(arc.get_end(), radius=0.07, color=WHITE)).scale(1.3)
        name = am(self.CHANNEL, 64 if PORTRAIT else 70, weight=BOLD)
        tag = lat(self.TAGLINE, 24, color=DIM)
        g = VGroup(logo, VGroup(name, tag).arrange(DOWN, buff=0.18)).arrange(DOWN if PORTRAIT else RIGHT, buff=0.45)
        return g.move_to(L["cx"] * RIGHT)

    def beat_brand(self, c, frac=0.55):
        brand = self.build_brand()
        series = self.badge(self.BADGE, size=26).next_to(brand, DOWN, buff=0.6)
        self.sfx("sparkle", -12)
        self.play(DrawBorderThenFill(brand[0]), Write(brand[1][0]), run_time=c.t(frac * 0.6))
        self.play(FadeIn(brand[1][1], shift=UP * 0.2), FadeIn(series, shift=UP * 0.2), run_time=c.t(frac * 0.4))
        self.brand = VGroup(brand, series)

    # ------------------------------------------------------------------ question card
    def build_question(self, q, highlight=("not",)):
        """q = {"stem": str, "options": {"A": str, ...}}; exact exam wording.
        Long questions: try smaller type at full width first (re-wraps to fewer lines, stays readable),
        and only shrink the whole card as a last resort."""
        avail = L["top"] - L["sub_top"]
        for k in (1.0, 0.93, 0.86, 0.8, 0.75):
            card = self._build_question(q, highlight, k)
            if card.height <= avail:
                break
        if card.height > avail:
            card.scale(avail / card.height, about_edge=UP)
        return card

    def _build_question(self, q, highlight, k):
        W = L["max_w"]
        f_body, f_opt = round(L["body"] * k), round(L["opt"] * k)
        badge = self.badge(self.BADGE)
        if "$" in q["stem"]:   # inline maths: LaTeX wrap (Text-based wrap would show the raw $…$ markup)
            hl = tuple(h for h in highlight if "$" not in h)
            import re as _re
            parts = [p for p in _re.split(r"(?<=[.?])\s+(?=[A-Z])", q["stem"]) if p] if "matrix" in q["stem"] else [q["stem"]]
            # tall display maths (a matrix) squeezes everything onto one tiny line: give each sentence its own block
            blocks = [texwrap(p, W, f_body * 1.25, bold=True, hl=hl, hl_color=C_BAD) for p in parts]
            stem = VGroup(*blocks).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            stem.hl = VGroup(*[b.hl for b in blocks])
            self.q_hl = VGroup(*[g for b in blocks for g in b.hl if len(g)])
        elif q["stem"].strip().isalpha() and q["stem"].strip().isupper():
            # one-word synonym item ("PHONEY", "THEFT"): the paper's section instruction + the word, big
            chip = self.badge("SYNONYM", color=C_ACC, size=max(18, f_body - 10))
            ins = lat("Choose the word closest in meaning to:", f_body - 6, color=INK)
            word = lat(q["stem"].strip(), round(f_body * 2.1), color="#E879F9", weight=BOLD)
            stem = VGroup(VGroup(chip, ins).arrange(RIGHT, buff=0.25), word).arrange(DOWN, buff=0.22)
            fit(stem, W)
            self.q_hl = VGroup(word)
        else:
            stem = wrap(q["stem"], W, f_body, weight=BOLD, break_at=";")
            self.q_hl = VGroup()
            for h in highlight:  # colour the key word(s) ("not") on whichever line they fall
                hits = [g for g in (find_word(line, h) for line in stem) if g is not None]
                if not hits and " " in h:   # phrase wrapped over a line break ("small | intestine"): word by word
                    hits = [g for w in h.split() for g in (find_word(line, w) for line in stem) if g is not None]
                for g in hits:
                    g.set_color(C_BAD)
                    self.q_hl.add(g)
        rows = VGroup()
        for letter, text in q["options"].items():
            lt = lat(letter, f_opt + 6, color=C_ACCENT, weight=BOLD)
            bw = W - (1.55 if PORTRAIT else 2.3)
            # \dfrac: inline \frac is typeset at script size and is unreadable as an answer option
            short_frac = len(text.replace("$", "")) < 40 and text.strip().startswith("$")   # bare maths answer: big (TeX at a given size is ~30 % smaller than Pango text: 1.8 only matched plain rows)
            body = (texwrap(text.replace("\\frac", "\\dfrac"), bw, f_opt * (2.2 if short_frac else 1.4), bold=False)
                    if "$" in text else wrap(text, bw, f_opt))
            h = max(body.height + 0.36, 0.78)
            box = RoundedRectangle(corner_radius=0.14, width=W, height=h, stroke_color=DIM, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            lt.move_to(box.get_left() + RIGHT * (0.32 if PORTRAIT else 0.42))
            body.next_to(lt, RIGHT, buff=0.28 if PORTRAIT else 0.38).align_to(box, UP).shift(DOWN * 0.18)
            if len(body) == 1:
                body.set_y(box.get_y())
            rows.add(VGroup(box, lt, body))
        rows.arrange(DOWN, buff=0.12 if PORTRAIT else 0.16)
        card = VGroup(badge, stem, rows).arrange(DOWN, buff=0.3 if PORTRAIT else 0.38)
        card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        self.q_badge, self.q_stem, self.opts, self.qcard = badge, stem, rows, card
        return card

    def beat_card_in(self, c, frac=0.85, start=0.0):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
        c.until(start)
        self.play(AddTextLetterByLetter(self.q_stem[0]) if len(self.q_stem) == 1 else Write(self.q_stem),
                  run_time=c.left(frac))

    def beat_read_option(self, c, i):
        row = self.opts[i]
        self.sfx("pop", -14)
        self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=c.t(0.12))
        for j, other in enumerate(self.opts):
            if j < i:
                other[0].set_stroke(DIM, width=2.5)
        self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=c.left(0.4))

    def beat_highlight_word(self, c, frac=0.5):
        """Pulse the highlighted word(s) (e.g. 'not') in the stem."""
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        # One box per stem line the highlight sits on: a phrase that wraps ("in | common") used to get a single box
        # spanning the full width of both lines. Tight sides: a word space is ~0.1 wide ("governance|of").
        lines = []
        for g in (grp if len(self.q_hl) else [grp]):
            for ln in lines:
                if abs(ln[0].get_y() - g.get_y()) < 0.15:
                    ln.append(g); break
            else:
                lines.append([g])
        box = VGroup()
        for ln in lines:
            piece = VGroup(*ln)
            b = SurroundingRectangle(piece, color=C_BAD, buff=0.08, corner_radius=0.08)
            b.stretch_to_fit_width(piece.width + 0.06)
            box.add(b)
        self.sfx("pop", -10)
        self.play(Create(box), run_time=c.t(frac * 0.5))   # no size pulse: any growth runs the word into its neighbours ("Themagnetic fieldcreated")
        self.play(Wiggle(box), run_time=c.left(0.7))
        self.not_box = box

    def phrase(self, row, phrase):
        """VGroup of the glyphs of `phrase` inside option row's wrapped text (for underlines/highlights)."""
        out = VGroup()
        for line in row[2]:
            g = find_word(line, phrase)
            if g is not None:
                out.add(g)
                break
        return out

    def beat_countdown(self, c):
        ring = Circle(radius=0.7, color=C_ACCENT, stroke_width=8, fill_color=BG, fill_opacity=0.9)
        if PORTRAIT:
            cb = self.qcard.get_bottom()[1] if hasattr(self, "qcard") else 0.0
            if cb - L["sub_top"] >= 1.6:      # room between the card and the subtitle: centre it there
                ring.scale(0.9).move_to(L["cx"] * RIGHT + UP * (cb + L["sub_top"]) / 2)
            else:                             # tall card: small ring right of the (short) "3… 2… 1…" subtitle
                ring.scale(0.6).move_to(RIGHT * 2.3 + DOWN * 3.15)
        else:
            ring.scale(0.85).move_to(RIGHT * (config.frame_width / 2 - 0.8) + UP * (config.frame_height / 2 - 0.8))
        ring.set_z_index(20)
        icon = MathTex(r"\|", font_size=60, color=C_ACCENT).move_to(ring).set_z_index(21)
        self.play(GrowFromCenter(ring), FadeIn(icon), run_time=0.35)
        k = len(c.onsets)
        starts = [c.onsets[k - 3 + i] if k >= 3 else c.dur * (0.55 + 0.15 * i) for i in range(3)]
        prev = icon
        for n, st in zip(("3", "2", "1"), starts):
            c.until(st)
            num = lat(n, 64, weight=BOLD).move_to(ring).set_z_index(21)
            self.sfx("tick", -6)
            self.play(FadeOut(prev, scale=1.4), FadeIn(num, scale=0.6), run_time=0.25)
            prev = num
        self.play(FadeOut(VGroup(ring, prev)), run_time=c.left(0.6))

    def mark(self, i, ok=True, label=None):
        """✓ or ✗ on the right edge of option row i (returns the mark, not yet added)."""
        m = (check_mark(r=0.2 if PORTRAIT else 0.26) if ok else x_mark(r=0.2 if PORTRAIT else 0.26)).move_to(
            self.opts[i][0].get_right() + LEFT * (0.3 if PORTRAIT else 0.42))
        if label:
            t = am(label, 24, color=C_GOOD if ok else C_BAD, weight=BOLD).next_to(m, LEFT, buff=0.15)
            m = VGroup(m, t)
        return m.set_z_index(10)

    def beat_answer(self, c, key, verdicts, head="ትክክለኛው መልስ"):
        """verdicts: {"A": True(true statement)/False, ...}; key: the answer letter."""
        letters = list(verdicts)
        self.qcard.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        self.play(FadeIn(self.qcard), run_time=c.t(0.12))
        marks = VGroup()
        for i, L_ in enumerate(letters):
            m = self.mark(i, ok=verdicts[L_])
            marks.add(m)
            self.sfx("pop", -16)
            self.play(FadeIn(m, scale=0.5), run_time=c.t(0.07))
        k = letters.index(key)
        row = self.opts[k]
        self.sfx("sparkle", -6)
        self.sfx("ding", -10, 0.1)
        tag = self.badge("ANSWER  " + key, color=C_ACC, size=22)
        content_right = VGroup(*row[1:]).get_right()[0] if len(row) > 1 else row[0].get_left()[0]
        inside_x = row[0].get_right()[0] - 0.85 - tag.width / 2
        if tag.height > row[0].height - 0.1:
            tag.scale_to_fit_height(row[0].height - 0.1)
            inside_x = row[0].get_right()[0] - 0.85 - tag.width / 2
        # Inside the answer's own row (right side, before the ✓) when the option text leaves room. When the text runs
        # that far, the tag would hide the answer's own deciding words ("…positive x-axis"), so it rides on the row's
        # top border instead, smaller, on an opaque plate: the full answer text stays readable.
        tag.move_to([inside_x, row[0].get_y(), 0]).set_z_index(15)
        if inside_x - tag.width / 2 <= content_right + 0.2:
            # Small and mostly ABOVE the border: it may dip ~0.08 into this row's top padding (0.18) and the gap /
            # dimmed row above, never into the option's first line (two-line options in 9:16: "…of aggregate").
            tag.scale_to_fit_height(min(tag.height, 0.28))
            tag.move_to([row[0].get_right()[0] - 0.85 - tag.width / 2, row[0].get_top()[1] + 0.06, 0])
            plate = BackgroundRectangle(tag, color="#2A2610", fill_opacity=1, buff=0.06).set_z_index(14)
            tag = VGroup(plate, tag)
        self.play(row[0].animate.set_stroke(C_ACC, width=7).set_fill("#2A2610", opacity=1),
                  *[self.opts[j].animate.set_opacity(0.45) for j in range(len(letters)) if j != k],
                  FadeIn(tag, shift=LEFT * 0.2), run_time=c.t(0.18))
        self.play(Flash(row[1], color=C_ACC, line_length=0.35, num_lines=14), run_time=c.left(0.6))
        self.answer_grp = VGroup(marks, tag)
        self.answer_tag, self.answer_k = tag, k

    # ------------------------------------------------------------------ cards
    def card(self, head, body, color=C_ACC, fill="#1A1A12"):
        h = am(head, 44, weight=BOLD, color=color)
        content = VGroup(h, *body).arrange(DOWN, buff=0.35)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=color, stroke_width=3,
                                   fill_color=fill, fill_opacity=1)
        return VGroup(box, content).move_to(L["cx"] * RIGHT + (UP * 1.0 if PORTRAIT else UP * 0.25))

    def beat_card(self, c, head, body, color=C_ACC):
        g = self.card(head, body, color)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.18))
        n = len(content) - 1
        for i, b in enumerate(content[1:]):
            c.until(c.onset(i + 1, 0.25 + 0.6 * i / max(n, 1)) - 0.1)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=min(0.6, c.left(0.5)))
        self.wait(max(0, min(0.3, c.left(0.2))))
        return g

    def at(self, c, marker, early=0.08):
        """Seconds into cue `c` where the narrator reaches `marker` (a substring of the cue's tts text), snapped to
        the nearest real phrase onset when one is within 0.8 s. Use with c.until(self.at(c, "word"))."""
        tts = self.script["cues"][c.id]["tts"]
        i = max(0, tts.find(marker))
        t = c.dur * i / max(1, len(tts))
        if c.onsets:
            near = min(c.onsets, key=lambda o: abs(o - t))
            if abs(near - t) < 0.8:
                t = near
        return max(0.0, t - early)

    def row_chip(self, i, content, color=C_BAD, size=None, cover=0.0):
        """Small 'why' chip inside option row i, right-aligned before the ✓/✗ mark, never over the option text.
        content: a string (Amharic with Latin terms) or a list of mobjects laid out left→right.
        cover: when the option is a full sentence there is no free space; allow the chip to lie over up to this
        fraction of the row (right side) — the wrong row's text is dimmed anyway (e.g. cover=0.6)."""
        row = self.opts[i]
        size = size or (22 if PORTRAIT else 24)
        parts = [am(content, size, color=INK)] if isinstance(content, str) else list(content)
        g = VGroup(*parts).arrange(RIGHT, buff=0.2)
        box = RoundedRectangle(corner_radius=0.12, width=g.width + 0.35, height=min(row[0].height - 0.12, g.height + 0.22),
                               stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
        chip = VGroup(box, g.move_to(box))
        left_lim = VGroup(*row[1:]).get_right()[0] + 0.3
        right_lim = row[0].get_right()[0] - (0.75 if PORTRAIT else 0.85)
        if cover > 0:
            left_lim = min(left_lim, right_lim - cover * row[0].width)
        if chip.width > right_lim - left_lim:
            chip.scale_to_fit_width(max(0.5, right_lim - left_lim))
        if chip.height > row[0].height - 0.08:
            chip.scale_to_fit_height(row[0].height - 0.08)
        return chip.move_to([right_lim - chip.width / 2, row[0].get_y(), 0]).set_z_index(12)

    def beat_why_wrong(self, c, reasons, color=C_BAD, cover=0.0):
        """After beat_answer: one chip per wrong option, each landing on the next spoken phrase of cue c.
        reasons: {"A": "short reason", ...} (or lists of mobjects). Rows are brought back to full opacity first."""
        letters = list(self.opts_letters) if hasattr(self, "opts_letters") else ["A", "B", "C", "D"][:len(self.opts)]
        chips = VGroup()
        items = [(letters.index(k), v) for k, v in reasons.items() if k in letters]
        tag = getattr(self, "answer_tag", None)   # an ANSWER tag hanging over a neighbour row would collide with chips
        if tag is not None and tag in self.get_top_level_mobjects() + list(self.mobjects):
            box = self.opts[self.answer_k][0]
            inside = tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01
            if not inside:
                self.play(FadeOut(tag), run_time=0.2)
        for n, (i, v) in enumerate(items):
            c.until(c.onset(n, 0.1 + 0.75 * n / max(len(items), 1)) - 0.05)
            # episodes may override row_chip with the older (i, content, color) signature
            chip = self.row_chip(i, v, color, cover=cover) if cover else self.row_chip(i, v, color)
            chips.add(chip)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1 if cover == 0 else 0.6), FadeIn(chip, shift=LEFT * 0.2),
                      run_time=min(0.5, max(0.2, c.left(0.3))))
        self.why_chips = chips
        return chips

    def beat_recap(self, c, lines, head="ማጠቃለያ", color=C_GOOD):
        """Animated recap card before the outro: up to 3 short lines, each ticked off with a popping check as the
        narrator reaches it (one spoken phrase per line, separated by ፣/።). Returns the card group."""
        rows = VGroup(*[VGroup(check_mark(r=0.2), am(t, L["body"] - 4, color=INK)).arrange(RIGHT, buff=0.3)
                        for t in lines[:3]]).arrange(DOWN, aligned_edge=LEFT, buff=0.34)
        g = self.card(head, [rows], color)
        box, content = g
        for r in rows:
            r[0].set_opacity(0)
            r[1].set_opacity(0)
        self.sfx("whoosh", -12)
        self.play(FadeIn(box, scale=0.9), Write(content[0]), run_time=c.t(0.12))
        n = len(rows)
        for i, r in enumerate(rows):
            c.until(c.onset(i, 0.15 + 0.7 * i / max(n, 1)) - 0.05)
            self.sfx("pop", -12)
            self.play(r[0].animate.set_opacity(1).scale(1.0), FadeIn(r[1].set_opacity(1), shift=RIGHT * 0.3),
                      Flash(r[0], color=color, line_length=0.18, num_lines=10, flash_radius=0.3),
                      run_time=min(0.55, max(0.2, c.left(0.4))))
        self.play(LaggedStart(*[Indicate(r[0], color=C_ACC, scale_factor=1.25) for r in rows], lag_ratio=0.25),
                  run_time=max(0.3, min(1.0, c.left(0.6))))
        return g   # exiting the cue waits out the rest of the voice

    def beat_next(self, c, qno, topic):
        """Series continuity: what the next episode solves."""
        nxt = lat(f"Question {qno}", 60, weight=BOLD, color=C_ACCENT)
        t = am(topic, 40)
        lbl = am("ቀጣይ ክፍል", 34, color=DIM)
        arrow = Arrow(LEFT, RIGHT, color=C_ACCENT, stroke_width=8).scale(0.6)
        g = VGroup(lbl, VGroup(nxt, arrow).arrange(RIGHT, buff=0.3), t).arrange(DOWN, buff=0.35).move_to(L["cx"] * RIGHT + UP * 0.6)
        self.play(FadeIn(lbl, shift=DOWN * 0.2), run_time=c.t(0.12))
        self.sfx("whoosh", -10)
        self.play(FadeIn(nxt, shift=LEFT * 0.6), GrowArrow(arrow), run_time=c.t(0.25))
        self.play(Write(t), run_time=c.t(0.3))
        self.play(arrow.animate.shift(RIGHT * 0.25), rate_func=there_and_back, run_time=c.left(0.7))

    def cta_icons(self):
        bubble = VGroup(RoundedRectangle(corner_radius=0.2, width=1.2, height=0.8, color=INK, stroke_width=5),
                        Polygon([-0.25, -0.4, 0], [0.05, -0.4, 0], [-0.3, -0.7, 0], color=INK, stroke_width=5,
                                fill_color=BG, fill_opacity=1))
        bubble.add(VGroup(*[Dot(radius=0.07, color=INK) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(bubble[0]))
        sub = VGroup(RoundedRectangle(corner_radius=0.18, width=1.4, height=0.8, fill_color=C_BAD, fill_opacity=1,
                                      stroke_width=0), Triangle(fill_color=WHITE, fill_opacity=1, stroke_width=0)
                     .scale(0.22).rotate(-PI / 2))
        share = VGroup(Arrow(LEFT * 0.5 + DOWN * 0.3, RIGHT * 0.5 + UP * 0.3, color=INK, stroke_width=7, buff=0),
                       Line(LEFT * 0.55 + DOWN * 0.45, RIGHT * 0.55 + DOWN * 0.45, color=INK, stroke_width=5))
        labels = [lat(s, 22, color=DIM) for s in ("comment", "follow" if PORTRAIT else "subscribe", "share")]
        icons = VGroup(*[VGroup(i, l).arrange(DOWN, buff=0.25) for i, l in zip((bubble, sub, share), labels)])
        return icons.arrange(RIGHT, buff=0.6 if PORTRAIT else 0.9)

    def beat_outro(self, c):
        brand = self.build_brand().shift(UP * (2.2 if PORTRAIT else 1.2))
        icons = self.cta_icons().next_to(brand, DOWN, buff=0.85)
        self.play(FadeIn(brand, scale=0.9), run_time=c.t(0.15))
        for i, ic in enumerate(icons):
            c.until(c.onset(i, 0.15 + 0.22 * i))
            self.sfx("pop", -12)
            self.play(FadeIn(ic, scale=0.5, shift=UP * 0.2), run_time=0.35)
        self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
