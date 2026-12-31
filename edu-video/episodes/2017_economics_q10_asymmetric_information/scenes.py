"""2017 E.C. Economics · Question 10 — "Asymmetric information is a situation when;"  (answer A; no key, textbook)

Asymmetric information: one side of a deal (buyer or seller) knows more, or better, than the other. Symmetric =
balanced / equal; the prefix a- = "not" → asymmetric = unequal. Classic case: the used car — the seller knows the
engine's hidden defect, the buyer does not; it also runs the other way (the buyer of health insurance knows more
about their own health than the insurer). B (same information) is symmetric information, the exact opposite; C (free
riders) is the public-goods problem; D (no agreement on price) is ordinary bargaining.
The pictures:
    hook: seller · used car · buyer, a "?" thought bubble over each; two neutral tags "= same info?" and
    "≠ different info?" (neither singled out).
    trap (B lit): "same type" underlined = symmetric; beside the stem: symmetric ≈ asymmetric ? → ↔ opposite.
    split: a mirror-symmetric butterfly under "symmetric" (= equal); "a" drops in front → "asymmetric", one wing
    shrinks (≠, unequal).
    define: seller and buyer trade (goods →, ← money); info stacks grow with live counters 5 vs 1.
    car: the used car; the seller's bubble shows the engine with a pink crack, the buyer's bubble only a shiny
    car and "?".
    scale: a balance with information blocks; live counters; it tilts towards the seller (5 vs 1).
    insurance: the same balance relabelled insurer / insured (heart): the blocks swap and it tilts the other way.
    signal: two look-alike cars, "?" over both (buyers doubt: adverse selection); a warranty shield on the good
    car turns its "?" into a tick.
    answer A, why B / C / D fail, exam tip, recap, next: Question 11.
Colours: asymmetric fuchsia · symmetric / equal lavender · seller orange · buyer sky · information blocks teal ·
hidden defect pink · warranty amber · insured / health lime · insurer indigo · trap yellow · fails red.
The trap, split, define, scale, insurance, signal, why, tip and recap beats appear only in the 16:9 cut.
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
from thumbnails import (butterfly, bubble, car, engine, heart, info_block, insurer, person,  # noqa: E402
                        shield)

Q = json.loads((HERE / "script.json").read_text())["question"]

C_ASY = "#E879F9"      # asymmetric — fuchsia
C_SYM = "#C4B5FD"      # symmetric / equal — lavender
C_SEL = "#FB923C"      # seller — orange
C_BUY = "#38BDF8"      # buyer — sky
C_INFO = "#2DD4BF"     # information blocks — teal
C_DEF = "#F472B6"      # the hidden defect — pink
C_WAR = "#FBBF24"      # warranty — amber
C_HEA = "#A3E635"      # insured person / health — lime
C_INS = "#818CF8"      # insurer — indigo
FPS = 1 / 30

VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["asymmetric = ያልተመጣጠነ", "አንዱ ወገን የበለጠ ያውቃል", "መልሱ A"]
# per-phrase kit beats: lock their steps to the narrator's words
MARKS = {"why": ("አንድ", "ነጻ", "በዋጋ"), "recap": ("ኤሲሜትሪክ", "አንዱ", "መልሱ"),
         "outro": ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም")}

_vs.SUB_COLOURS += [(r"[Aa]symmetric( information)?", C_ASY), (r"\bsymmetric\b", C_SYM),
                    (r"warranty", C_WAR), (r"insurance", C_INS), (r"adverse selection", C_DEF)]

if PORTRAIT:
    H = dict(title=(L["cx"], 4.4), tsz=60, g=0.45, sx=-2.6, bx=2.0, cx=-0.3, ps=1.0, cs=0.75,
             bub=(1.4, 1.05), qsz=70, lsz=26, tags=((L["cx"], -0.65), (L["cx"], -1.7)), tagsz=32)
    K = dict(title=(L["cx"], 4.9), g=0.85, sx=-2.65, bx=2.05, cx=-0.3, ps=0.95, cs=0.7, lsz=24,
             sb=(-1.85, 3.2), bb=(1.2, 3.2), bw=(2.5, 1.9), es=0.95, ms=0.36, qsz=60, ksz=24)
else:
    H = dict(title=(0.0, 2.95), tsz=72, g=-1.75, sx=-4.6, bx=4.6, cx=0.0, ps=1.35, cs=1.25,
             bub=(1.7, 1.25), qsz=84, lsz=28, tags=((0.0, 1.8), (0.0, 0.72)), tagsz=34)
    K = dict(title=(0.0, 3.15), g=-1.8, sx=-5.3, bx=5.3, cx=0.0, ps=1.3, cs=1.45, lsz=28,
             sb=(-3.7, 1.25), bb=(3.7, 1.25), bw=(3.3, 2.3), es=1.35, ms=0.55, qsz=76, ksz=26)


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


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q10"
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
            yield c

    def at(self, c, marker, early=0.08):
        """seconds into cue c where the narrator reaches `marker`: its share of the text spread over the voiced span
        (first onset → end of voice), snapped to the nearest phrase onset within 0.7 s."""
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(marker)
        if i < 0:
            print(f"[q10] WARNING: marker {marker!r} not in cue {c.id}", flush=True)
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

    # ------------------------------------------------------------------ the deal: seller · car · buyer
    def deal(self, lay, show_labels=True):
        g = lay["g"]
        seller = person(lay["ps"], C_SEL, "seller").move_to(P(lay["sx"], g), aligned_edge=DOWN)
        buyer = person(lay["ps"], C_BUY, "buyer").move_to(P(lay["bx"], g), aligned_edge=DOWN)
        cr = car(lay["cs"]).move_to(P(lay["cx"], g), aligned_edge=DOWN)
        x0, x1 = (L["cx"] - L["max_w"] / 2, L["cx"] + L["max_w"] / 2) if PORTRAIT else (-6.8, 6.8)
        ground = Line(P(x0, g), P(x1, g), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        labs = VGroup()
        if show_labels:
            for who, col, en, x in ((seller, C_SEL, "seller", lay["sx"]), (buyer, C_BUY, "buyer", lay["bx"])):
                lab = VGroup(am("ሻጭ" if en == "seller" else "ገዢ", lay["lsz"], color=col, weight=BOLD),
                             lat(en, lay["lsz"] - 8, color=DIM)).arrange(RIGHT, buff=0.12)
                labs.add(lab.next_to(P(x, g), DOWN, buff=0.18))
        return dict(seller=seller, buyer=buyer, car=cr, ground=ground, labs=labs)

    def think(self, who, center, size, tail):
        b = bubble(size[0], size[1], tail=tail)
        b.move_to(center)
        return b

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            title = VGroup(lat("Asymmetric", H["tsz"], color=C_ASY, weight=BOLD),
                           lat("information", H["tsz"] - 4, color=INK, weight=BOLD)).arrange(DOWN, buff=0.1)
        else:
            title = VGroup(lat("Asymmetric", H["tsz"], color=C_ASY, weight=BOLD),
                           lat("information", H["tsz"], color=INK, weight=BOLD)).arrange(RIGHT, buff=0.3)
        fit(title)
        title.move_to(P(*H["title"]))
        D = self.deal(H)
        self.sfx("whoosh", -10)
        self.play(FadeIn(title, shift=DOWN * 0.2), Create(D["ground"]), FadeIn(D["car"], shift=RIGHT * 0.3),
                  FadeIn(D["seller"], shift=UP * 0.2), FadeIn(D["buyer"], shift=UP * 0.2), FadeIn(D["labs"]),
                  run_time=c.t(0.1))
        self.until_at(c, "ገዢና")
        bw, bh = H["bub"]
        off = 0.3 if PORTRAIT else 0.4
        bs = self.think(D["seller"], D["seller"].get_top() + UP * (bh / 2 + 0.25) + RIGHT * off, H["bub"], DL)
        bb = self.think(D["buyer"], D["buyer"].get_top() + UP * (bh / 2 + 0.25) + LEFT * off, H["bub"], DR)
        qs = VGroup(*[lat("?", H["qsz"], color=C_ACC, weight=BOLD).move_to(b.main) for b in (bs, bb)])
        self.sfx("pop", -10)
        self.play(FadeIn(bs, scale=0.6), FadeIn(bb, scale=0.6), run_time=0.35)
        self.play(FadeIn(qs, scale=1.5), run_time=0.3)
        self.until_at(c, "አንድ")
        t1 = neutral_tag([lat("=", H["tagsz"], weight=BOLD), am("ተመሳሳይ መረጃ?", H["tagsz"], weight=BOLD)],
                         H["tagsz"])
        t2 = neutral_tag([lat("≠", H["tagsz"], weight=BOLD), am("የተለያየ መረጃ?", H["tagsz"], weight=BOLD)],
                         H["tagsz"])
        t1.move_to(P(*H["tags"][0]))
        t2.move_to(P(*H["tags"][1]))
        self.sfx("pop", -12)
        self.play(FadeIn(t1, shift=UP * 0.2), run_time=0.4)
        self.until_at(c, "ወይስ")
        self.sfx("pop", -12)
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.4)
        self.play(Wiggle(qs[0]), Wiggle(qs[1]), run_time=max(FPS, min(0.9, c.left(0.7))))
        self.hook = VGroup(title, *D.values(), bs, bb, qs, t1, t2)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("Asymmetric information",))
        for g in self.q_hl:
            g.set_color(C_ASY)

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.3))
        self.until_at(c, "የሚባለው", 0.1)
        grp = self.q_hl if len(self.q_hl) else self.q_stem
        box = SurroundingRectangle(grp, color=C_ASY, buff=0.08, corner_radius=0.08)
        self.sfx("pop", -12)
        self.play(Create(box), run_time=0.4)
        self.play(Wiggle(box), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.q_box = box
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

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)
            r[1].set_color(C_ACCENT)
            r[2].set_color(INK)

    # ------------------------------------------------------------------ trap: symmetric looks like asymmetric (YouTube)
    def beat_trap(self, c):
        B = self.opts[1]
        self.sfx("pop", -12)
        self.play(B[0].animate.set_stroke(C_ACC, width=5), B[1].animate.set_color(C_ACC), run_time=0.4)
        self.until_at(c, "ሲሜትሪክና")
        same = self.phrase(B, "same type")
        if not len(same):
            same = self.phrase(B, "same")
        if not len(same):
            same = B[2]
        ul = Line(same.get_corner(DL) + DOWN * 0.06, same.get_corner(DR) + DOWN * 0.06, color=C_SYM, stroke_width=5)
        self.sfx("pop", -10)
        self.play(Create(ul), same.animate.set_color(C_SYM), run_time=0.4)
        sz = 26
        # the card fills the width: the comparison sits in the strip between the card and the subtitle
        y = self.qcard.get_bottom()[1] - 0.42
        p1 = pill([lat("same type", sz, color=C_SYM, weight=BOLD), lat("=", sz + 4, weight=BOLD),
                   lat("symmetric", sz, color=C_SYM, weight=BOLD), lat("≈", sz + 4, weight=BOLD),
                   lat("asymmetric", sz, color=C_ASY, weight=BOLD), lat("?", sz + 4, color=C_ACC, weight=BOLD)],
                  C_ACC, sz)
        p1.scale_to_fit_height(min(p1.height, 0.62)).move_to(P(L["cx"], y))
        self.play(FadeIn(p1, shift=UP * 0.15), Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=0.5)
        self.until_at(c, "ትርጉማቸው")
        p2 = pill([lat("symmetric", sz, color=C_SYM, weight=BOLD), lat("↔", sz + 4, color=C_ACC, weight=BOLD),
                   lat("asymmetric", sz, color=C_ASY, weight=BOLD), am("ተቃራኒ ናቸው", sz, color=C_ACC, weight=BOLD)],
                  C_ACC, sz)
        p2.scale_to_fit_height(p1.height).move_to(p1)
        self.sfx("boing", -12)
        self.play(FadeOut(p1), FadeIn(p2, scale=1.1), run_time=0.45)
        self.play(Wiggle(p2[1][1], scale_value=1.3), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ split: a + symmetric (YouTube)
    def beat_split(self, c):
        xl, xr, wy, by, ly = -3.6, 3.6, 2.6, 0.35, -1.75
        w1 = lat("symmetric", 70, color=C_SYM, weight=BOLD).move_to(P(xl, wy))
        bf1 = butterfly(1.6, C_SYM).move_to(P(xl, by))
        mir1 = DashedLine(P(xl, by + 1.25), P(xl, by - 1.25), dash_length=0.12, color=INK, stroke_width=3)
        self.sfx("whoosh", -10)
        self.play(FadeIn(w1, shift=DOWN * 0.2), FadeIn(bf1, scale=0.8), run_time=c.t(0.08))
        self.play(Create(mir1), run_time=0.4)
        self.until_at(c, "የተመጣጠነ")
        lab1 = VGroup(am("የተመጣጠነ · እኩል", 36, color=C_SYM, weight=BOLD), lat("balanced · equal", 24, color=DIM)
                      ).arrange(DOWN, buff=0.1).move_to(P(xl, ly))
        eq = lat("=", 54, color=INK, weight=BOLD).move_to(P(xl, by - 1.15))
        self.sfx("pop", -12)
        self.play(FadeIn(lab1, shift=UP * 0.2), FadeIn(eq, scale=1.4),
                  Indicate(bf1.left, color=C_SYM, scale_factor=1.0), Indicate(bf1.right, color=C_SYM, scale_factor=1.0),
                  run_time=0.6)
        self.until_at(c, "ኤሲሜትሪክ")
        arr = Arrow(P(-1.0, by), P(1.0, by), buff=0, color=DIM, stroke_width=6)
        w2 = lat("symmetric", 70, color=C_SYM, weight=BOLD)
        a = lat("a", 70, color=C_ASY, weight=BOLD)
        a.next_to(w2, LEFT, buff=0.03).align_to(w2[0], DOWN)      # on the baseline of "s" (not the y's descender)
        word = VGroup(a, w2).move_to(P(xr, wy))
        bf2 = butterfly(1.6, C_SYM).move_to(P(xr, by))
        mir2 = DashedLine(P(xr, by + 1.25), P(xr, by - 1.25), dash_length=0.12, color=INK, stroke_width=3)
        self.play(GrowArrow(arr), TransformFromCopy(w1, w2), TransformFromCopy(bf1, bf2), run_time=0.6)
        self.add(mir2)
        a.shift(UP * 1.2).set_opacity(0)
        self.sfx("boing", -10)
        self.play(a.animate.shift(DOWN * 1.2).set_opacity(1), w2.animate.set_color(C_ASY), run_time=0.45)
        neg = pill([lat("a-", 26, color=C_ASY, weight=BOLD), lat("=", 26, weight=BOLD), am("አይደለም · not", 24, color=INK)],
                   C_ASY, 26).next_to(word, DOWN, buff=0.18)
        self.play(FadeIn(neg, shift=DOWN * 0.1), bf2.right.animate.scale(0.55, about_point=P(xr, by)).set_color(C_ASY),
                  bf2.left.animate.set_color(C_ASY), run_time=0.6)
        self.until_at(c, "ያልተመጣጠነ")
        lab2 = VGroup(am("ያልተመጣጠነ", 36, color=C_ASY, weight=BOLD), lat("unbalanced · unequal", 24, color=DIM)
                      ).arrange(DOWN, buff=0.1).move_to(P(xr, ly))
        ne = lat("≠", 54, color=C_BAD, weight=BOLD).move_to(P(xr, by - 1.15))
        self.sfx("pop", -12)
        self.play(FadeIn(lab2, shift=UP * 0.2), FadeIn(ne, scale=1.4), run_time=0.45)
        self.play(Circumscribe(VGroup(word, lab2), color=C_ASY, buff=0.15), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ define: one side knows more (YouTube)
    def info_stack(self, n, x, y0, s=1.15):
        blocks = VGroup(*[info_block(s) for _ in range(n)]).arrange(UP, buff=0.06)
        return blocks.move_to(P(x, y0), aligned_edge=DOWN)

    def beat_define(self, c):
        g, xs, xb = -1.75, -5.3, 5.3
        seller = person(1.25, C_SEL, "seller").move_to(P(xs, g), aligned_edge=DOWN)
        buyer = person(1.25, C_BUY, "buyer").move_to(P(xb, g), aligned_edge=DOWN)
        labs = VGroup(*[VGroup(am(a, 28, color=col, weight=BOLD), lat(e, 20, color=DIM)).arrange(RIGHT, buff=0.12)
                        .next_to(P(x, g), DOWN, buff=0.18)
                        for a, e, col, x in (("ሻጭ", "seller", C_SEL, xs), ("ገዢ", "buyer", C_BUY, xb))])
        self.play(FadeIn(seller, shift=UP * 0.2), FadeIn(buyer, shift=UP * 0.2), FadeIn(labs), run_time=c.t(0.07))
        self.until_at(c, "ግብይት")
        y1, y2 = -0.55, -1.25
        a1 = Arrow(P(-4.4, y1), P(4.4, y1), buff=0, color=DIM, stroke_width=5)
        a2 = Arrow(P(4.4, y2), P(-4.4, y2), buff=0, color=DIM, stroke_width=5)
        goods = car(0.32).move_to(P(0, y1 + 0.32))
        money = VGroup(Circle(radius=0.2, fill_color=C_WAR, fill_opacity=1, stroke_color="#92400E", stroke_width=3),
                       am("ብር", 14, color="#78350F", weight=BOLD)).move_to(P(0, y2 - 0.32))
        money[1].move_to(money[0])
        tl = VGroup(am("ግብይት", 30, color=INK, weight=BOLD), lat("· transaction", 22, color=DIM)
                    ).arrange(RIGHT, buff=0.12).move_to(P(0, 0.35))
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(goods, shift=RIGHT * 0.4), FadeIn(money, shift=LEFT * 0.4),
                  FadeIn(tl), run_time=0.7)
        self.until_at(c, "አንዱ")
        top = seller.get_top()[1] + 0.2
        ss, bs = self.info_stack(5, xs, top), self.info_stack(1, xb, top)
        ns, nb = ValueTracker(0), ValueTracker(0)
        rs = VGroup(am("መረጃ", 24, color=C_INFO, weight=BOLD), counter(ns, C_SEL, 50)).arrange(DOWN, buff=0.08)
        rb = VGroup(am("መረጃ", 24, color=C_INFO, weight=BOLD), counter(nb, C_BUY, 50)).arrange(DOWN, buff=0.08)
        rs.move_to(P(xs + 1.45, top + 1.1))
        rb.move_to(P(xb - 1.45, top + 1.1))
        self.play(FadeIn(rs), FadeIn(rb), run_time=0.25)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in ss], lag_ratio=0.35),
                  ns.animate.set_value(5), rate_func=linear, run_time=1.6)
        self.play(FadeIn(bs[0], shift=DOWN * 0.3), nb.animate.set_value(1), run_time=0.4)
        ne = lat("≠", 70, color=C_ASY, weight=BOLD).move_to(P(0, top + 1.1))
        self.play(FadeIn(ne, scale=1.4), Indicate(ss, color=C_SEL, scale_factor=1.0), run_time=0.5)
        self.until_at(c, "ያልተመጣጠነ")
        dfn = pill([lat("Asymmetric information", 28, color=C_ASY, weight=BOLD), lat("=", 28, weight=BOLD),
                    am("አንዱ ወገን የበለጠ ያውቃል", 28, color=INK, weight=BOLD)], C_ASY, 28)
        fit(dfn, 9.4)
        dfn.move_to(P(0, 3.25))
        self.sfx("ding", -10)
        self.play(FadeIn(dfn, shift=DOWN * 0.2), run_time=0.45)
        self.play(Circumscribe(dfn, color=C_ASY, buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the used car (both cuts)
    def beat_car(self, c, tiktok=False):
        D = self.deal(K)
        title = VGroup(am("ያገለገለ መኪና", K["ksz"] + 10, color=INK, weight=BOLD), lat("· used car", K["ksz"], color=DIM)
                       ).arrange(RIGHT, buff=0.15).move_to(P(*K["title"]))
        self.sfx("whoosh", -10)
        self.play(FadeIn(D["car"], shift=RIGHT * 0.4), Create(D["ground"]), FadeIn(D["seller"], shift=UP * 0.2),
                  FadeIn(D["buyer"], shift=UP * 0.2), FadeIn(D["labs"]), FadeIn(title, shift=DOWN * 0.2),
                  run_time=c.t(0.08))
        self.until_at(c, "ሻጩ")
        bs = self.think(D["seller"], P(*K["sb"]), K["bw"], DL)
        en = engine(K["es"]).move_to(bs.main.get_center() + UP * 0.12 * K["es"])
        k1 = am("ያውቃል", K["ksz"], color=C_SEL, weight=BOLD).next_to(en, DOWN, buff=0.08)
        if k1.get_bottom()[1] < bs.main.get_bottom()[1] + 0.1:
            k1.move_to(P(bs.main.get_x(), bs.main.get_bottom()[1] + 0.12 + k1.height / 2))
        self.sfx("pop", -10)
        self.play(FadeIn(bs, scale=0.6), run_time=0.3)
        self.play(FadeIn(en, scale=0.7), run_time=0.3)
        self.play(Flash(en.crack, color=C_DEF, line_length=0.2, flash_radius=0.35), FadeIn(k1), run_time=0.45)
        self.until_at(c, "ገዢው")
        bb = self.think(D["buyer"], P(*K["bb"]), K["bw"], DR)
        mini = car(K["ms"]).move_to(bb.main.get_center() + DOWN * 0.1 * K["es"] + LEFT * 0.3 * K["es"])
        q = lat("?", K["qsz"], color=C_ACC, weight=BOLD).next_to(mini, RIGHT, buff=0.1)
        k2 = am("አያውቅም", K["ksz"], color=C_BUY, weight=BOLD).next_to(VGroup(mini, q), DOWN, buff=0.04)
        if k2.get_bottom()[1] < bb.main.get_bottom()[1] + 0.1:
            k2.move_to(P(bb.main.get_x(), bb.main.get_bottom()[1] + 0.12 + k2.height / 2))
        self.sfx("pop", -10)
        self.play(FadeIn(bb, scale=0.6), run_time=0.3)
        self.play(FadeIn(mini, scale=0.7), FadeIn(q, scale=1.5), FadeIn(k2), run_time=0.4)
        if tiktok:
            self.until_at(c, "መረጃቸው")
            ys = (-0.35, -1.05)
            rows = VGroup()
            for (lab, col, n), y in zip((("ሻጭ", C_SEL, 5), ("ገዢ", C_BUY, 1)), ys):
                blocks = VGroup(*[info_block(0.9) for _ in range(n)]).arrange(RIGHT, buff=0.06)
                r = VGroup(am(lab, 28, color=col, weight=BOLD), blocks).arrange(RIGHT, buff=0.25)
                r.move_to(P(L["cx"] - 2.9, y), aligned_edge=LEFT)
                rows.add(r)
            res = pill([lat("≠", 32, color=C_ASY, weight=BOLD), am("የተለያየ መረጃ", 28, color=C_ASY, weight=BOLD)],
                       C_ASY, 28).move_to(P(L["cx"], -1.95))
            self.sfx("pop", -10)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.4), run_time=0.6)
            self.play(FadeIn(res, scale=1.1), Wiggle(q), run_time=max(0.3, min(0.8, c.left(0.6))))
        else:
            self.until_at(c, "አያውቅም")
            self.play(Wiggle(q, scale_value=1.3), Indicate(en.crack, color=C_DEF, scale_factor=1.0),
                      run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the information balance (YouTube)
    BAL = dict(px=0.0, py=1.55, half=3.5, hang=2.4, pw=2.2, ang=0.22)

    def ends(self):
        B, th = self.BAL, self.th.get_value()
        piv = P(B["px"], B["py"])
        d = np.array([np.cos(th), np.sin(th), 0.0]) * B["half"]
        return piv - d, piv + d

    def plate(self, side):
        e = self.ends()[side]
        return e + DOWN * self.BAL["hang"]

    def slot(self, side, k):
        """position of the k-th information block on a plate: two columns, bottom up."""
        row, col = divmod(k, 2)
        return self.plate(side) + P((col - 0.5) * 0.56, 0.24 + row * 0.38)

    def build_balance(self):
        B = self.BAL
        self.th = ValueTracker(0.0)
        piv = P(B["px"], B["py"])
        post = Line(piv, P(B["px"], -2.0), color="#64748B", stroke_width=10).set_z_index(-2)
        base = RoundedRectangle(corner_radius=0.08, width=1.8, height=0.22, fill_color="#334155", fill_opacity=1,
                                stroke_color=INK, stroke_width=2).move_to(P(B["px"], -2.05))
        knob = Dot(piv, radius=0.12, color=INK).set_z_index(3)
        beam = always_redraw(lambda: Line(*self.ends(), color="#CBD5E1", stroke_width=10))

        def hanger(side):
            def f():
                e, pl = self.ends()[side], self.plate(side)
                w = B["pw"] / 2
                return VGroup(Line(e, pl + LEFT * w, color=DIM, stroke_width=3),
                              Line(e, pl + RIGHT * w, color=DIM, stroke_width=3),
                              Line(pl + LEFT * w, pl + RIGHT * w, color=INK, stroke_width=8))
            return always_redraw(f)
        hangs = VGroup(hanger(0), hanger(1))
        self.n_info = [ValueTracker(0), ValueTracker(0)]
        labs, reads = VGroup(), VGroup()
        for side, (a, e, col) in enumerate((("ሻጭ", "seller", C_SEL), ("ገዢ", "buyer", C_BUY))):
            lab = VGroup(am(a, 30, color=col, weight=BOLD), lat(e, 20, color=DIM)).arrange(RIGHT, buff=0.12)
            lab.add_updater(lambda m, s=side: m.next_to(self.plate(s), DOWN, buff=0.15))
            rd = VGroup(am("መረጃ", 22, color=C_INFO, weight=BOLD), counter(self.n_info[side], col, 44)
                        ).arrange(DOWN, buff=0.06)
            dx = -1.75 if side == 0 else 1.75
            rd.add_updater(lambda m, s=side, dx=dx: m.move_to(self.plate(s) + P(dx, 0.55)))
            labs.add(lab)
            reads.add(rd)
        self.bal = dict(post=post, base=base, knob=knob, beam=beam, hangs=hangs, labs=labs, reads=reads,
                        blocks=[[], []])
        return self.bal

    def add_blocks(self, side, n, rt, color=C_INFO):
        """n new information blocks drop onto a plate (the beam stays still meanwhile); they then ride the plate."""
        have = len(self.bal["blocks"][side])
        new = []
        for k in range(have, have + n):
            b = info_block(1.0, color).move_to(self.slot(side, k))
            b.set_z_index(2)
            new.append(b)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.4) for b in new], lag_ratio=0.3),
                  self.n_info[side].animate.set_value(have + n), rate_func=linear, run_time=rt)
        for k, b in enumerate(new, start=have):
            b.add_updater(lambda m, s=side, k=k: m.move_to(self.slot(s, k)))
        self.bal["blocks"][side] += new

    def remove_blocks(self, side, n, rt):
        gone = self.bal["blocks"][side][-n:]
        self.bal["blocks"][side] = self.bal["blocks"][side][:-n]
        for b in gone:
            b.clear_updaters()
        self.play(*[FadeOut(b, shift=UP * 0.3) for b in gone],
                  self.n_info[side].animate.set_value(len(self.bal["blocks"][side])), run_time=rt)
        self.remove(*gone)

    def tilt(self, to, rt):
        self.play(self.th.animate.set_value(to), run_time=rt, rate_func=rate_functions.ease_in_out_sine)

    def beat_scale(self, c):
        Bl = self.build_balance()
        head = pill([am("የመረጃ ሚዛን", 30, color=C_INFO, weight=BOLD), lat("· information balance", 22, color=DIM)],
                    C_INFO, 30).move_to(P(-3.6, 3.35))
        self.play(FadeIn(Bl["post"]), FadeIn(Bl["base"]), FadeIn(Bl["knob"]), Create(Bl["beam"]),
                  FadeIn(Bl["hangs"]), FadeIn(Bl["labs"]), FadeIn(Bl["reads"]), FadeIn(head, shift=DOWN * 0.2),
                  run_time=c.t(0.08))
        self.sfx("pop", -12)
        self.add_blocks(0, 5, 0.8)
        self.add_blocks(1, 1, 0.3)
        self.until_at(c, "ሻጩ")
        self.sfx("whoosh", -12)
        self.tilt(self.BAL["ang"], 0.9)
        arr = Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=C_SEL, stroke_width=8)
        arr.next_to(Bl["blocks"][0][-1], UP, buff=0.2)
        lab = am("ወደ ሻጩ", 26, color=C_SEL, weight=BOLD).next_to(arr, UP, buff=0.1)
        self.play(GrowArrow(arr), FadeIn(lab), run_time=0.4)
        self.until_at(c, "ይህ")
        res = pill([lat("Asymmetric information", 26, color=C_ASY, weight=BOLD), lat("=", 26, weight=BOLD),
                    am("ያልተመጣጠነ መረጃ", 26, color=C_ASY, weight=BOLD)], C_ASY, 26)
        fit(res, 6.2)
        res.move_to(P(3.55, 3.35))
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=DOWN * 0.15), run_time=0.45)
        self.play(Circumscribe(res, color=C_ASY, buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.scale_extra = VGroup(head, arr, lab, res)
        self.tail(c)

    def beat_insurance(self, c):
        Bl = self.bal
        head, arr, lab, res = self.scale_extra
        flip = pill([lat("⇄", 28, color=C_ACC, weight=BOLD), am("በተገላቢጦሽ", 28, color=C_ACC, weight=BOLD),
                     lat("· the other way", 22, color=DIM)], C_ACC, 28).move_to(head)
        self.sfx("whoosh", -12)
        self.play(FadeOut(head), FadeIn(flip, shift=DOWN * 0.2), FadeOut(arr), FadeOut(lab),
                  res.animate.set_opacity(0.35), run_time=c.t(0.08))
        self.until_at(c, "መድን")
        ins = insurer(0.75)
        ins.add_updater(lambda m: m.move_to(self.plate(0) + P(1.75, 0.05), aligned_edge=DOWN))
        hr = heart(0.9)
        hr.add_updater(lambda m: m.move_to(self.plate(1) + P(-1.65, 0.6)))
        new_labs = VGroup()
        for side, (a, e, col) in enumerate((("ሻጭ", "insurer", C_INS), ("ገዢ", "insured", C_HEA))):
            nl = VGroup(am(a, 30, color=col, weight=BOLD), lat(e, 20, color=DIM)).arrange(RIGHT, buff=0.12)
            nl.next_to(self.plate(side), DOWN, buff=0.15)
            new_labs.add(nl)
        old = Bl["labs"]
        for m in old:
            m.clear_updaters()
        self.sfx("pop", -12)
        self.play(FadeOut(old), FadeIn(new_labs), FadeIn(ins, scale=0.7), FadeIn(hr, scale=0.7), run_time=0.5)
        self.remove(old)
        for side, m in enumerate(new_labs):
            m.add_updater(lambda mm, s=side: mm.next_to(self.plate(s), DOWN, buff=0.15))
        Bl["labs"] = new_labs
        self.until_at(c, "ጤና")
        self.remove_blocks(0, 4, 0.35)
        self.add_blocks(1, 4, 0.55, color=C_INFO)
        self.sfx("whoosh", -12)
        self.tilt(-self.BAL["ang"], 0.8)
        self.until_at(c, "የበለጠ")
        arr2 = Arrow(UP * 0.6, DOWN * 0.6, buff=0, color=C_HEA, stroke_width=8)
        arr2.next_to(Bl["blocks"][1][-1], UP, buff=0.2)
        lab2 = am("ወደ ገዢው", 26, color=C_HEA, weight=BOLD).next_to(arr2, UP, buff=0.1)
        self.play(GrowArrow(arr2), FadeIn(lab2), run_time=0.4)
        self.play(Indicate(hr, color=C_HEA, scale_factor=1.0), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ signal: warranty (YouTube)
    def beat_signal(self, c):
        g = -1.7
        c1 = car(1.2).move_to(P(-3.0, g), aligned_edge=DOWN)
        c2 = car(1.2).move_to(P(1.6, g), aligned_edge=DOWN)
        buyer = person(1.2, C_BUY, "buyer").move_to(P(5.7, g), aligned_edge=DOWN)
        seller = person(1.1, C_SEL, "seller").move_to(P(-6.1, g), aligned_edge=DOWN)
        ground = Line(P(-6.8, g), P(6.8, g), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        blab = VGroup(am("ገዢ", 26, color=C_BUY, weight=BOLD), lat("buyer", 18, color=DIM)).arrange(RIGHT, buff=0.1
                                                                                                   ).next_to(P(5.7, g), DOWN, buff=0.15)
        self.play(Create(ground), FadeIn(c1, shift=RIGHT * 0.3), FadeIn(c2, shift=RIGHT * 0.3),
                  FadeIn(buyer, shift=UP * 0.2), FadeIn(blab), run_time=c.t(0.08))
        self.until_at(c, "ይጠራጠራሉ")
        qs = VGroup(*[lat("?", 80, color=C_ACC, weight=BOLD).next_to(cr, UP, buff=0.25) for cr in (c1, c2)])
        head = pill([am("ገዢዎች ይጠራጠራሉ", 28, color=C_BUY, weight=BOLD), lat("· adverse selection", 22, color=DIM)],
                    C_BUY, 28).move_to(P(0, 3.25))
        self.sfx("boing", -12)
        self.play(LaggedStart(*[FadeIn(q, scale=1.5) for q in qs], lag_ratio=0.3), FadeIn(head, shift=DOWN * 0.2),
                  run_time=0.6)
        self.play(Wiggle(qs[0]), Wiggle(qs[1]), run_time=0.6)
        self.until_at(c, "ሻጮች")
        slab = VGroup(am("ጥሩ ሻጭ", 24, color=C_SEL, weight=BOLD), lat("good seller", 18, color=DIM)
                      ).arrange(DOWN, buff=0.04).next_to(P(-6.1, g), DOWN, buff=0.12)
        self.play(FadeIn(seller, shift=RIGHT * 0.3), FadeIn(slab), run_time=0.4)
        self.until_at(c, "ዋስትና")
        sh = shield(1.4).move_to(c1.get_center() + UP * 0.05).set_z_index(5)
        wl = pill([am("ዋስትና", 28, color=C_WAR, weight=BOLD), lat("· warranty", 22, color=DIM)], C_WAR, 28)
        wl.next_to(head, DOWN, buff=0.3).set_x(-3.0)
        self.sfx("ding", -10)
        self.play(FadeIn(sh, scale=1.6), FadeIn(wl, shift=DOWN * 0.15), run_time=0.5)
        self.until_at(c, "ጥራታቸውን")
        tick = VGroup(Circle(radius=0.36, fill_color=C_WAR, fill_opacity=1, stroke_color=WHITE, stroke_width=3),
                      VMobject(stroke_color=BG, stroke_width=9).set_points_as_corners(
                          [[-0.16, 0.0, 0], [-0.04, -0.13, 0], [0.18, 0.15, 0]])).move_to(qs[0])
        self.sfx("pop", -10)
        self.play(FadeOut(qs[0], scale=0.5), FadeIn(tick, scale=0.5), run_time=0.4)
        self.play(Flash(tick, color=C_WAR, line_length=0.25, flash_radius=0.55), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal (YouTube)
    def beat_why(self, c):
        self.beat_why_wrong(c, {"B": [lat("=", 22, weight=BOLD), lat("symmetric", 22, color=C_SYM, weight=BOLD),
                                      am("(እኩል መረጃ)", 20, color=INK)],
                                "C": [lat("free rider", 22, weight=BOLD), lat("→", 22, weight=BOLD),
                                      lat("public goods", 22, color=INK, weight=BOLD)],
                                "D": [am("የዋጋ ድርድር ብቻ", 20, color=INK, weight=BOLD),
                                      lat("(bargaining)", 20, color=DIM)]}, cover=0.6)
        self.tail(c, 0.3)

    def beat_tip(self, c):
        f = 34
        l1 = VGroup(am("ማን የበለጠ ያውቃል?", f + 2, weight=BOLD), lat("(who knows more?)", f - 12, color=DIM)
                    ).arrange(RIGHT, buff=0.2)
        l2 = VGroup(am("አንዱ ወገን ብቻ", f, weight=BOLD), lat("→", f, weight=BOLD),
                    lat("asymmetric", f - 2, color=C_ASY, weight=BOLD)).arrange(RIGHT, buff=0.2)
        l3 = VGroup(am("ሁለቱም እኩል", f, weight=BOLD, color=DIM), lat("→", f, weight=BOLD, color=DIM),
                    lat("symmetric", f - 2, color=C_SYM, weight=BOLD)).arrange(RIGHT, buff=0.2)
        g = self.card("የፈተና ምክር", [l1, l2, l3])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for mk, b in (("ማን", content[1]), ("አንዱ", content[2]), ("ያልተመጣጠነ", content[3])):
            self.until_at(c, mk, 0.1)
            self.sfx("pop", -12)
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(content[2], color=C_ACC, buff=0.08), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok
    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        r1 = am("ማን የበለጠ ያውቃል?", 40, weight=BOLD)
        r2 = VGroup(am("አንዱ ወገን ብቻ", 32, weight=BOLD), lat("→", 32, weight=BOLD)).arrange(RIGHT, buff=0.2)
        r3 = lat("asymmetric information", 34, color=C_ASY, weight=BOLD)
        content = VGroup(head, r1, r2, r3).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.4)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.until_at(c, "ማን", 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.35)
        self.play(FadeIn(r3, shift=UP * 0.2), run_time=0.35)
        self.play(Circumscribe(r1, color=C_ACC), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q10):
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
        with self.cue("split") as c:
            self.clear(c.t(0.05))
            self.beat_split(c)
        with self.cue("define") as c:
            self.clear(c.t(0.05))
            self.beat_define(c)
        with self.cue("car") as c:
            self.clear(c.t(0.05))
            self.beat_car(c)
        with self.cue("scale") as c:
            self.clear(c.t(0.05))
            self.beat_scale(c)
        with self.cue("insurance") as c:
            self.beat_insurance(c)
        with self.cue("signal") as c:
            self.clear(c.t(0.05))
            self.beat_signal(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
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
            self.beat_next(c, 11, "ትምህርት ለአሠሪው ምን ይነግራል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            self.until_at(c, "ያልተመጣጠነ", 0.1)
            box = SurroundingRectangle(self.q_hl if len(self.q_hl) else self.q_stem, color=C_ASY, buff=0.08,
                                       corner_radius=0.08)
            self.play(Create(box), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in self.opts], lag_ratio=0.25),
                      run_time=max(0.6, min(1.4, c.left(0.75))))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_car") as c:
            self.clear(c.t(0.04))
            self.beat_car(c, tiktok=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 11", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
