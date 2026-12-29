"""2017 E.C. English · Question 9 — who the passage blames for the life of a homeless person: answer A.

What the animation shows:
    * hook: "ተጠያቂው ማነው?" with a pointer swinging between two plain white chips, "government policy?" and
      "the homeless themselves?" (neither coloured).
    * the trap: the ¶2 excerpt beside the shrunken question card; B, C and D each light up on the excerpt — all three
      words really are in the passage — then the people who say them turn blue: "who blames them?"
    * the BLAME CHAIN (¶2): speaker chips (blue) with grey "blame" arrows to their scapegoats (orange); the scapegoats
      that are options carry their letter (D government policy, C bureaucratic infrastructure, B Republicans);
      Democrats ⇄ Republicans point both ways.
    * "Everyone seems to have a scapegoat": a dashed "they say" frame round the whole chain, stamped "not the writer's".
    * the TURN: the writer's own sentence (teal): "most responsible" ↔ "least blame", then "the homeless themselves",
      and the writer's single arrow to that chip (A).
    * support: ¶3 "chosen the life styles" and ¶6 "content to remain" pinned to the chip.
    * why the others fail: chips in the option rows naming who blames each (Democrats / courts / advocates).
Colours: speakers blue · others' scapegoats orange · the writer and the group the writer blames teal ·
"according to the passage" / "most responsible" yellow · "blame" arrows grey.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

C_HL = C_ACC          # "according to the passage" / "most responsible"   -> yellow
C_SPK = "#38BDF8"     # the people who blame (advocates, courts …)        -> blue
C_GOAT = "#FB923C"    # their scapegoats (policy, bureaucracy …)          -> orange
C_WRT = "#2DD4BF"     # the writer and the group the writer blames        -> teal
C_ARR = "#94A3B8"     # "blame" arrows / "they say"                       -> grey
C_PAPER = "#161B26"

_vs.SUB_COLOURS += [(r"[Aa]ccording to the passage", C_HL), (r"scapegoats?", C_GOAT)]

VERDICT = {"A": True, "B": False, "C": False, "D": False}

S_TRAP = ("“Advocates of the homeless blame government policy; … the courts blame the bureaucratic "
          "infrastructure; the Democrats blame the Republicans …”")
S_TURN = ("“With all this finger-pointing, the group most responsible for the homeless being the way they are "
          "received the least blame. That group is the homeless themselves.”")
S_TT = "“… the group most responsible … received the least blame. That group is the homeless themselves.”"
S_P3 = "“… many of them seem to have chosen the life styles they lead.”"
S_P6 = "“… these homeless are content to remain as they are.”"

# (speaker, scapegoat, option letter) — ¶2's blame chain
ROWS = [("advocates", "government policy", "D"), ("politicians", "legal system", None),
        ("courts", "bureaucratic infrastructure", "C"), ("Democrats", "Republicans", "B"),
        ("the public", "economy · drugs", None)]


def pill(text, color, size=24, fill=BG, maker=lat, txt=None):
    """rounded chip; text may hold "\n" for a centred two-line chip."""
    parts = [maker(s, size, color=txt or color, weight=BOLD) for s in text.split("\n")]
    t = VGroup(*parts).arrange(DOWN, buff=0.08)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.26, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.96)
    return VGroup(box, t.move_to(box))


def wbox(g, color, sw=4, buff=0.06):
    return SurroundingRectangle(g, color=color, buff=buff, corner_radius=0.06, stroke_width=sw)


def span(lines, phrase):
    """glyphs of `phrase` inside wrapped `lines`, even when it runs over a line break (one slice per line)."""
    full, pos = "", []
    for li, ln in enumerate(lines):
        src = getattr(ln, "src", ln.text)
        for ci, ch in enumerate(src):
            full += ch
            pos.append((li, ci))
        full += " "
        pos.append(None)
    i = full.find(phrase)
    while i >= 0:
        b = full[i - 1] if i > 0 else " "
        a = full[i + len(phrase)] if i + len(phrase) < len(full) else " "
        if not b.isalpha() and not a.isalpha():
            break
        i = full.find(phrase, i + 1)
    if i < 0:
        return None
    by_line = {}
    for p in pos[i:i + len(phrase)]:
        if p is not None:
            by_line.setdefault(p[0], []).append(p[1])
    out = VGroup()
    for li, cis in by_line.items():
        ln = lines[li]
        src = getattr(ln, "src", ln.text)
        ligfree = len(ln.submobjects) == len(src)
        idx = [ci if ligfree else len(src[:ci].replace(" ", "")) for ci in cis if ligfree or src[ci] != " "]
        if idx:
            out.add(ln[min(idx):max(idx) + 1])
    return out


def boxes(g, color, sw=4):
    return VGroup(*[wbox(part, color, sw) for part in g])


def panel(scene, tag, text, size, width, color=DIM, tag_color=C_WRT, line_buff=0.2):
    lines = wrap(text, width, size, weight=BOLD, line_buff=line_buff)
    tg = scene.badge(tag, color=tag_color, size=18)
    inner = VGroup(tg, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    box = RoundedRectangle(corner_radius=0.18, width=max(width, lines.width) + 0.6, height=inner.height + 0.45,
                           stroke_color=color, stroke_width=2.5, fill_color=C_PAPER, fill_opacity=1).set_z_index(-2)
    inner.move_to(box)
    g = VGroup(box, inner)
    g.lines, g.box = lines, box
    return g


def letter_tag(letter, chip):
    t = lat(letter, 20, color=BG, weight=BOLD)
    disc = Circle(radius=0.2, fill_color=C_ACCENT, fill_opacity=1, stroke_color=BG, stroke_width=3)
    return VGroup(disc, t.move_to(disc)).move_to(chip.get_corner(UR) + LEFT * 0.05 + UP * 0.02).set_z_index(6)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · English · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def tail(self, c):
        self.wait(max(1 / 30, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    # ------------------------------------------------------------------ hook: who is to blame?
    def beat_hook(self, c):
        head = am("ተጠያቂው ማነው?", 84 if not PORTRAIT else 66, color=INK, weight=BOLD)
        if PORTRAIT:
            head.move_to([L["cx"], 3.6, 0])
            spots = [np.array([L["cx"] - 1.6, 0.5, 0]), np.array([L["cx"] + 1.6, 0.5, 0])]
            texts = ("government\npolicy?", "the homeless\nthemselves?")
            size, maxw = 32, 3.0
        else:
            head.move_to([0, 2.1, 0])
            spots = [np.array([-3.6, -0.8, 0]), np.array([3.6, -0.8, 0])]
            texts = ("government policy?", "the homeless themselves?")
            size, maxw = 38, 5.6
        chips = [pill(t, INK, size) for t in texts]
        for ch, sp in zip(chips, spots):
            if ch.width > maxw:
                ch.scale_to_fit_width(maxw)
            ch.move_to(sp)
        base = head.get_bottom() + DOWN * 0.15
        ang = ValueTracker(-PI / 2)
        rlen = np.linalg.norm(spots[0] - base) - (0.9 if not PORTRAIT else 1.0)
        ptr = always_redraw(lambda: Arrow(base, base + rlen * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                                          buff=0, color=C_HL, stroke_width=7, max_tip_length_to_length_ratio=0.12))
        self.sfx("whoosh", -8)
        self.play(FadeIn(head, shift=DOWN * 0.3), run_time=0.5)
        self.add(ang, ptr)
        a0 = np.arctan2(*(spots[0] - base)[1::-1])
        a1 = np.arctan2(*(spots[1] - base)[1::-1])
        self.until_at(c, "የመንግሥት", 0.2)
        self.sfx("pop", -10)
        self.play(ang.animate.set_value(a0), FadeIn(chips[0], scale=0.7), run_time=0.45)
        self.until_at(c, "ወይስ", 0.1)
        self.sfx("pop", -10)
        self.play(ang.animate.set_value(a1), FadeIn(chips[1], scale=0.7), run_time=0.45)
        c.until(c.dur - 1.3)
        self.sfx("boing", -10)
        self.play(ang.animate.set_value(-PI / 2), Wiggle(head), run_time=max(1 / 30, min(0.8, c.left(0.7))))
        self.hook_grp = VGroup(head, *chips)
        self.hook_ptr = (ang, ptr)

    def end_hook(self, rt):
        ang, ptr = self.hook_ptr
        ptr.clear_updaters()
        self.play(FadeOut(self.hook_grp, shift=UP * 0.4), FadeOut(ptr), run_time=rt)
        self.remove(self.hook_grp, ptr, ang)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("According to the passage",))
        self.hl_acc = VGroup(*self.q_hl)
        self.hl_blame = span(self.q_stem, "to blame")   # may wrap over a line break: one slice per line
        for g in self.hl_blame:
            self.q_hl.add(g)
        for g in self.q_hl:
            g.set_color(C_HL)

    def hl_box(self, grp):
        return VGroup(*[wbox(g, C_HL) for g in grp])

    def beat_q1(self, c):
        self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.3))
        self.until_at(c, "በምንባቡ", 0.2)
        b1 = self.hl_box(self.hl_acc)
        self.play(Create(b1), run_time=0.4)
        self.play(Wiggle(b1), run_time=0.6)
        self.until_at(c, "ተጠያቂው", 0.2)
        b2 = self.hl_box(self.hl_blame)
        self.play(Create(b2), run_time=0.4)
        self.play(Wiggle(b2), run_time=max(0.3, min(0.8, c.left(0.5))))
        self.play(FadeOut(b1), FadeOut(b2), run_time=0.2)

    def beat_opts(self, c, start, marks):
        for j, mk in enumerate(marks):
            row = self.opts[start + j]
            c.until(self.at(c, mk) if j else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
            self.play(row[0].animate.set_stroke(DIM, width=2.5), run_time=0.15)
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ the trap: B, C, D are all in the passage
    def beat_trap(self, c):
        self.qcard.save_state()
        self.play(self.qcard.animate.scale(0.55).move_to([-3.6, 0.35, 0]), run_time=0.5)
        p = panel(self, "¶2", S_TRAP, 25, 5.4, tag_color=C_GOAT).move_to([3.5, 0.55, 0])
        self.play(FadeIn(p, shift=LEFT * 0.3), self.opts[0].animate.set_opacity(0.4), run_time=0.6)
        hits = {"B": "Republicans", "C": "bureaucratic infrastructure", "D": "government policy"}
        for mk, letter in (("ቢ፣", "B"), ("ሲ እና", "C"), ("ዲ፣", "D")):
            self.until_at(c, mk, 0.15)
            row = self.opts["ABCD".index(letter)]
            g = span(p.lines, hits[letter])
            self.sfx("pop", -12)
            self.play(row[0].animate.set_stroke(C_GOAT, width=5), g.animate.set_color(C_GOAT),
                      Create(boxes(g, C_GOAT, 3)), run_time=0.45)
        self.until_at(c, "ግን፣", 0.2)
        spk = VGroup(*[span(p.lines, w) for w in ("Advocates", "courts", "Democrats")])
        q = pill("ማን ነው የሚወቅሳቸው?", C_SPK, 26, maker=am).next_to(p, DOWN, buff=0.3)
        self.sfx("whoosh", -12)
        self.play(spk.animate.set_color(C_SPK), *[Create(boxes(g, C_SPK, 3)) for g in spk],
                  FadeIn(q, shift=UP * 0.2), run_time=0.6)
        self.play(Wiggle(q), run_time=max(0.3, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ the blame chain
    def build_chain(self, rows):
        if PORTRAIT:
            s, xs, xt, y0, dy, gap = 24, -1.6, -0.3, 3.85, 1.25, 0.1
            split = {"government policy": "government\npolicy", "bureaucratic infrastructure": "bureaucratic\ninfrastructure"}
        else:
            s, xs, xt, y0, dy, gap = 31, -2.5, 0.25, 2.3, 0.9, 0.12
            split = {}
        chain = []
        for i, (who, goat, letter) in enumerate(rows):
            y = y0 - i * dy
            sp = pill(who, C_SPK, s)
            sp.move_to([xs, y, 0], aligned_edge=RIGHT)
            tg = pill(split.get(goat, goat), C_GOAT, s, txt=INK if letter is None else C_GOAT)
            tg.move_to([xt, y, 0], aligned_edge=LEFT)
            two = who == "Democrats"
            off = 0.13 if two else 0.0
            a = Arrow([xs + gap, y + off, 0], [xt - gap, y + off, 0], buff=0, color=C_ARR, stroke_width=5,
                      max_tip_length_to_length_ratio=0.18 if PORTRAIT else 0.12)
            lab = lat("blame", 17, color=C_ARR).next_to(a, UP, buff=0.05)
            rev = (Arrow([xt - gap, y - off, 0], [xs + gap, y - off, 0], buff=0, color=C_ARR, stroke_width=5,
                         max_tip_length_to_length_ratio=0.18 if PORTRAIT else 0.12) if two else None)
            lt = letter_tag(letter, tg) if letter else None
            chain.append(dict(sp=sp, tg=tg, a=a, lab=lab, rev=rev, lt=lt))
        allg = VGroup(*[m for r in chain for m in (r["sp"], r["tg"], r["a"], r["lab"], r["rev"], r["lt"]) if m is not None])
        dx = L["cx"] - allg.get_x()
        for m in allg:
            m.shift(RIGHT * dx)
        if allg.width > L["max_w"]:
            k = L["max_w"] / allg.width
            ctr = allg.get_center()
            for m in allg:
                m.scale(k, about_point=ctr)
        return chain, allg

    def show_row(self, r, rt=0.9):
        self.sfx("pop", -14)
        self.play(FadeIn(r["sp"], shift=RIGHT * 0.25), run_time=rt * 0.3)
        self.play(GrowArrow(r["a"]), FadeIn(r["lab"]), run_time=rt * 0.35)
        anims = [FadeIn(r["tg"], scale=0.8)] + ([FadeIn(r["lt"], scale=0.5)] if r["lt"] is not None else [])
        self.play(*anims, run_time=rt * 0.35)

    def chain_header(self):
        tag = self.badge("¶2", color=C_GOAT, size=20)
        t = am("ማን ማንን ይወቅሳል?", 34 if not PORTRAIT else 32, weight=BOLD)
        g = VGroup(tag, t).arrange(RIGHT, buff=0.3)
        g.move_to([L["cx"], 3.62 if not PORTRAIT else 5.0, 0])
        return g

    def beat_chain(self, c):
        self.chain, self.chain_g = self.build_chain(ROWS)
        self.hdr = self.chain_header()
        self.play(FadeIn(self.hdr, shift=DOWN * 0.2), run_time=0.4)
        for i, mk in enumerate(("ተሟጋቾች", "ፖለቲከኞች", "ፍርድ")):
            self.until_at(c, mk, 0.3)
            self.show_row(self.chain[i])
        self.tail(c)

    def beat_parties(self, c):
        r = self.chain[3]
        self.show_row(r)
        self.until_at(c, "ሪፐብሊካኖች ደግሞ", 0.3)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(r["rev"]), Indicate(r["sp"], color=C_GOAT, scale_factor=1.0), run_time=0.6)
        self.until_at(c, "ሕዝቡም", 0.3)
        self.show_row(self.chain[4])
        arrows = VGroup(*[x["a"] for x in self.chain], r["rev"])
        self.play(LaggedStart(*[Indicate(a, color=WHITE, scale_factor=1.0) for a in arrows], lag_ratio=0.15),
                  run_time=max(0.4, min(1.2, c.left(0.6))))
        self.tail(c)

    def they_say(self, frame_buff=0.2):
        g = self.chain_g
        frame = DashedVMobject(RoundedRectangle(corner_radius=0.2, width=g.width + 2 * frame_buff + 0.2,
                                                height=g.height + 2 * frame_buff, stroke_color=C_ARR, stroke_width=3),
                               num_dashes=70).move_to(g)
        lab = pill("they say · ሌሎች ይላሉ", C_ARR, 20, maker=am, txt=INK)
        lab.move_to(frame.get_corner(UL) + RIGHT * (lab.width / 2 + 0.3)).set_z_index(5)
        stamp = VGroup(x_mark(r=0.22), am("የጸሐፊው ሀሳብ አይደለም", 28, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.2)
        sbox = RoundedRectangle(corner_radius=0.14, width=stamp.width + 0.4, height=stamp.height + 0.24,
                                stroke_color=C_BAD, stroke_width=3, fill_color=BG, fill_opacity=0.96)
        stamp = VGroup(sbox, stamp.move_to(sbox)).set_z_index(8)
        stamp.next_to(frame, DOWN, buff=0.18).set_x(L["cx"])
        return frame, lab, stamp

    def beat_scapegoat(self, c):
        self.until_at(c, "ሁሉም ሰው", 0.3)
        quote = wrap("“Everyone seems to have a scapegoat.”", 99, 32 if not PORTRAIT else 26, weight=BOLD)[0]
        find_word(quote, "scapegoat").set_color(C_GOAT)
        tag = self.badge("¶2", color=C_GOAT, size=20)
        new = VGroup(tag, quote).arrange(RIGHT, buff=0.3).move_to(self.hdr)
        fit(new, L["max_w"])
        self.play(FadeOut(self.hdr[1], shift=UP * 0.2), Transform(self.hdr[0], tag), FadeIn(quote, shift=UP * 0.2),
                  run_time=0.6)
        self.hdr.add(quote)
        self.until_at(c, "እነዚህ", 0.3)
        frame, lab, stamp = self.they_say()
        goats = VGroup(*[r["tg"] for r in self.chain])
        self.play(Create(frame), FadeIn(lab, shift=DOWN * 0.15), run_time=0.7)
        self.play(Indicate(goats, color=C_GOAT, scale_factor=1.0), run_time=0.6)
        self.until_at(c, "የጸሐፊው", 0.3)
        self.sfx("wrong", -14)
        self.play(self.chain_g.animate.set_opacity(0.45), FadeIn(stamp, scale=1.2), run_time=0.5)
        self.tail(c)

    # ------------------------------------------------------------------ the turn: the writer's own view
    def writer_row(self, y, vertical=False):
        wr = pill("the writer · ጸሐፊው", C_WRT, 28 if not PORTRAIT else 26, maker=am, txt=INK)
        tg = pill("the homeless themselves", C_WRT, 32 if not PORTRAIT else 28, txt=C_WRT)
        fit(tg, L["max_w"] - 0.4)
        if vertical:
            wr.move_to([L["cx"], y, 0])
            tg.move_to([L["cx"], y - 2.0, 0])
            a = Arrow(wr.get_bottom(), tg.get_top(), buff=0.12, color=C_WRT, stroke_width=8,
                      max_tip_length_to_length_ratio=0.2)
            lab = lat("blames", 20, color=C_WRT, weight=BOLD).next_to(a, RIGHT, buff=0.12)
        else:
            VGroup(wr, tg).arrange(RIGHT, buff=2.2).move_to([L["cx"], y, 0])
            a = Arrow(wr.get_right(), tg.get_left(), buff=0.12, color=C_WRT, stroke_width=8,
                      max_tip_length_to_length_ratio=0.15)
            lab = lat("blames", 20, color=C_WRT, weight=BOLD).next_to(a, UP, buff=0.08)
        lt = letter_tag("A", tg)
        return dict(wr=wr, tg=tg, a=a, lab=lab, lt=lt, g=VGroup(wr, tg, a, lab, lt))

    def beat_turn(self, c):
        if PORTRAIT:
            p = panel(self, "¶2 · the writer", S_TT, 30, 5.8, color=C_WRT).move_to([L["cx"], 3.35, 0])
        else:
            p = panel(self, "¶2 · the writer", S_TURN, 34, 11.0, color=C_WRT).move_to([0, 1.65, 0])
        fit(p, L["max_w"])
        turn = CurvedArrow(LEFT * 0.35, RIGHT * 0.35, angle=-PI * 0.9, color=C_WRT, stroke_width=6, tip_length=0.2)
        turn.next_to(p[1][0], RIGHT, buff=0.3)
        self.sfx("whoosh", -10)
        self.play(FadeIn(p, shift=UP * 0.3), Create(turn), run_time=0.7)
        self.until_at(c, "በጣም", 0.3)
        mr, lb = span(p.lines, "most responsible"), span(p.lines, "least blame")
        self.sfx("pop", -12)
        self.play(mr.animate.set_color(C_HL), Create(boxes(mr, C_HL)), run_time=0.45)
        self.play(lb.animate.set_color(C_GOAT), Create(boxes(lb, C_GOAT)), run_time=0.45)
        self.until_at(c, "ያ ቡድን", 0.3)
        th = span(p.lines, "the homeless themselves")
        self.sfx("ding", -12)
        self.play(th.animate.set_color(C_WRT), Create(boxes(th, C_WRT, 5)), run_time=0.5)
        wr = self.writer_row(0.75 if PORTRAIT else -1.25, vertical=PORTRAIT)
        wr["tg"][1].set_z_index(4)
        self.play(FadeIn(wr["wr"], shift=RIGHT * 0.2), run_time=0.35)
        self.play(GrowArrow(wr["a"]), FadeIn(wr["lab"]), FadeIn(wr["tg"][0]), run_time=0.45)
        self.play(TransformFromCopy(th, wr["tg"][1]), run_time=0.6)
        self.play(FadeIn(wr["lt"], scale=0.5), run_time=max(0.2, min(0.4, c.left(0.5))))
        self.turn_panel, self.turn_icon, self.wrow = p, turn, wr
        self.tail(c)

    # ------------------------------------------------------------------ support: ¶3 and ¶6 back it up
    def beat_support(self, c):
        wr = self.wrow
        self.play(FadeOut(self.turn_panel), FadeOut(self.turn_icon), wr["g"].animate.move_to([0, 2.55, 0]),
                  *[FadeOut(m) for m in self.mobjects if m not in (self._sub, wr["g"], self.turn_panel, self.turn_icon)
                    and m not in wr["g"].get_family()],
                  run_time=0.6)
        p3 = panel(self, "¶3", S_P3, 30, 5.0, color=C_WRT).move_to([-3.25, -0.35, 0])
        p6 = panel(self, "¶6", S_P6, 30, 5.0, color=C_WRT).move_to([3.25, -0.35, 0])
        tgt = wr["tg"]
        pins = [Line(p.get_top(), tgt.get_bottom() + RIGHT * (0.9 * sgn), color=C_WRT, stroke_width=4)
                for p, sgn in ((p3, -1), (p6, 1))]
        for p, pin, mk, ph, mk2 in ((p3, pins[0], "አንቀጽ ሦስትም", "chosen the life styles", "የመረጡ"),
                                    (p6, pins[1], "አንቀጽ ስድስትም", "content to remain", "ይረካሉ")):
            self.until_at(c, mk, 0.3)
            self.sfx("whoosh", -12)
            self.play(FadeIn(p, shift=UP * 0.3), run_time=0.5)
            self.until_at(c, mk2, 0.3)
            g = span(p.lines, ph)
            self.sfx("pop", -12)
            self.play(g.animate.set_color(C_WRT), Create(boxes(g, C_WRT)), Create(pin), run_time=0.6)
        self.play(Circumscribe(tgt, color=C_WRT), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    def beat_why(self, c):
        s = 24 if not PORTRAIT else 22
        items = [(1, "ቢ፣", "Democrats"), (2, "ሲ እና", "the courts"), (3, "ዲ፣", "advocates")]
        chips = VGroup()
        for i, mk, who in items:
            c.until(self.at(c, mk) if i > 1 else 0.3)
            ch = self.row_chip(i, [lat(who, s, color=C_SPK, weight=BOLD), am("ናቸው የሚወቅሱት", s, weight=BOLD)], C_BAD)
            chips.add(ch)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.until_at(c, "የጸሐፊው", 0.2)
        self.play(Indicate(chips, color=C_BAD, scale_factor=1.0), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_HL)
        l1 = VGroup(lat("“According to the passage”", 34, color=C_HL, weight=BOLD),
                    am("= የጸሐፊው ሀሳብ", 34, weight=BOLD)).arrange(RIGHT, buff=0.25)
        l2 = VGroup(check_mark(r=0.22), am("ጸሐፊው የሚለው", 32, color=C_WRT, weight=BOLD),
                    lat("“That group is …”", 30, color=C_WRT, weight=BOLD)).arrange(RIGHT, buff=0.25)
        l3 = VGroup(x_mark(r=0.22), am("ሌሎች ሰዎች ይላሉ", 32, color=C_ARR, weight=BOLD),
                    lat("“X blames Y”", 30, color=C_ARR, weight=BOLD)).arrange(RIGHT, buff=0.25)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_HL, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.25)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        self.until_at(c, "በምንባቡ", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "የጸሐፊውን", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከሌሎች", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l2, color=C_WRT), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_HL)
        l1 = VGroup(am("የጸሐፊው ሀሳብ", 38, color=C_WRT, weight=BOLD), lat("≠", 44, weight=BOLD),
                    am("የሌሎች አስተያየት", 38, color=C_ARR, weight=BOLD)).arrange(RIGHT, buff=0.25)
        l2 = VGroup(lat("“According to the passage”", 32, color=C_HL, weight=BOLD),
                    am("→ ጸሐፊው", 32, weight=BOLD)).arrange(RIGHT, buff=0.2)
        content = VGroup(head, l1, l2).arrange(DOWN, buff=0.45)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_HL, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.15))
        self.until_at(c, "የጸሐፊውን", 0.2)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=c.t(0.15))
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=max(0.2, min(0.6, c.left(0.5))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.end_hook(c.t(0.08))
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.beat_q1(c)
        with self.cue("optAB", subtitle=False) as c:   # options are on screen
            self.beat_opts(c, 0, ("ኤ፣", "ቢ፣"))
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, 2, ("ሲ፣", "ዲ፣"))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("chain") as c:
            self.clear(c.t(0.04))
            self.beat_chain(c)
        with self.cue("parties") as c:
            self.beat_parties(c)
        with self.cue("scapegoat") as c:
            self.beat_scapegoat(c)
        with self.cue("turn") as c:
            self.clear(c.t(0.04))
            self.beat_turn(c)
        with self.cue("support") as c:
            self.beat_support(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.qcard.restore()
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["ሁሉም ሌላውን ይወቅሳል (scapegoat)",
                                "ጸሐፊው → the homeless themselves",
                                "መልሱ A"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "ጥያቄ 10 · 'These' (¶2) ምንን ያመለክታል?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_card()
        with self.cue("tt_q") as c:
            self.end_hook(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.22))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            box = self.hl_box(self.q_hl)
            self.play(Create(box), run_time=0.3)
            self.play(Wiggle(box), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_chain") as c:
            self.clear(0.3)
            self.chain, self.chain_g = self.build_chain(ROWS[:4])
            self.hdr = self.chain_header()
            self.play(FadeIn(self.hdr, shift=DOWN * 0.2), run_time=0.3)
            for i, mk in enumerate(("ፖሊሲ", "ሕግ", "ቢሮክራሲ", "ሪፐብሊካኖች")):
                self.until_at(c, mk, 0.35)
                self.show_row(self.chain[i], rt=0.7)
            self.play(GrowArrow(self.chain[3]["rev"]), run_time=0.3)
            self.until_at(c, "እነዚህ", 0.3)
            frame, lab, stamp = self.they_say(0.15)
            self.play(Create(frame), FadeIn(lab, shift=DOWN * 0.15), FadeOut(self.hdr), run_time=0.5)
            self.sfx("wrong", -14)
            self.play(self.chain_g.animate.set_opacity(0.45), FadeIn(stamp, scale=1.2),
                      run_time=max(0.2, min(0.5, c.left(0.5))))
            self.tail(c)
        with self.cue("tt_turn") as c:
            self.clear(c.t(0.04))
            self.beat_turn(c)
        with self.cue("answer") as c:
            for m in self.mobjects:
                m.clear_updaters()
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "A", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.06))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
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
