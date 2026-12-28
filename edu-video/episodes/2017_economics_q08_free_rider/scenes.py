"""2017 E.C. Economics · Question 8 — which statement explains the free rider problem?  (answer B; no key, textbook)

A public good is non-excludable (nobody can be kept out) and non-rival (one person's use leaves the same amount for
the next). So people can enjoy it while letting others pay: free riders. Too little is paid, the market under-supplies
it (market failure), and governments provide it from taxes.
    A "excludable" — the word is flipped: public goods are NON-excludable   C the opposite: an incentive NOT to pay
    D free riding makes the market fail, not work efficiently
The picture: one night street with a lamp whose light follows a live fund (ValueTracker 0 … 1):
    3 payers (emerald) walk to the lamp box and drop coins → the lamp lights; 7 walkers (pink) stroll in under the
    same light without paying → "free riders". Live readouts: ከፋዮች · payers and ተጠቃሚዎች · users.
    The payers stop too → payers 3 → 0, the fund drains, the lamp goes dark for everyone; a needed-vs-provided bar
    pair shrinks with it → market failure. Government (indigo) collects tax coins from all ten → the lamp is back.
Public-good properties: a ticket gate dropped around a walker cannot keep the light off them (non-excludable, sky);
users 1 → 10 while "light each = 100 %" never drops (non-rival, lime).
Colours: payers emerald · free riders pink · light amber · non-excludable sky · non-rival lime · market failure rose ·
government / tax indigo · option key words peach.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import coin, defence, gov_building, lighthouse, person, street_lamp  # noqa: E402

Q = json.loads((HERE / "script.json").read_text())["question"]

C_PAY = "#34D399"      # payers — emerald
C_FREE = "#F472B6"     # free riders — pink
C_LIGHT = "#FDE68A"    # the lamp's light / the public good — amber
C_NX = "#38BDF8"       # non-excludable — sky
C_NR = "#A3E635"       # non-rival — lime
C_FAIL = "#FB7185"     # market failure / dark — rose
C_GOV = "#818CF8"      # government / tax — indigo
C_KEY = "#FDBA74"      # option key words — peach
DARK_BULB = "#334155"

_vs.SUB_COLOURS += [(r"free riders?", C_FREE), (r"non-excludable", C_NX), (r"(?<!non-)excludable", C_KEY),
                    (r"non-rival", C_NR), (r"market failure", C_FAIL), (r"\btax\b", C_GOV),
                    (r"[Pp]ublic goods?", C_LIGHT), (r"lighthouse", C_LIGHT)]

if PORTRAIT:
    S = dict(G=0.9, lamp_x=-1.5, ls=1.15, ps=0.8, xs=(-2.55, 1.95), box=(-3.1, 0.9), pay_in=-4.3, ride_in=4.6,
             head=(L["cx"], 5.0), panel=(L["cx"], -1.25), bars=(L["cx"], -2.0), bar_w=3.6, ro_sz=28,
             gov=(1.7, 4.3), gs=0.62, props=((L["cx"], -0.45), (L["cx"], -1.75)), prop_w=6.3)
else:
    S = dict(G=-1.5, lamp_x=-1.3, ls=1.25, ps=0.9, xs=(-2.4, 1.85), box=(-4.4, -1.5), pay_in=-7.0, ride_in=7.6,
             head=(0.0, 3.25), panel=(4.95, 1.75), bars=(4.75, -0.55), bar_w=3.2, ro_sz=30,
             gov=(4.95, 1.75), gs=0.85, props=((3.95, 1.75), (3.95, 0.05)), prop_w=5.6)


def P(xy):
    return np.array([xy[0], xy[1], 0.0])


def tag(text, color, size=24, fg=BG):
    t = (am if any(ord(ch) > 0x1200 for ch in text) else lat)(text, size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.2, fill_color=color,
                           fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def pill(parts, color, size=24, fill=BG):
    items = [p if isinstance(p, Mobject) else (am if any(ord(ch) > 0x1200 for ch in p) else lat)(
        p, size, color=color, weight=BOLD) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=0.14)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.26, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def counter(tracker, color, size):
    """a live whole number (the kit readout needs a label to keep its digits placed)."""
    num = DecimalNumber(tracker.get_value(), num_decimal_places=0, font_size=size, color=color)

    def upd(m):
        m.set_value(tracker.get_value())
        for sub in m.get_family():
            sub.set_z_index(20)
    num.add_updater(upd)
    return num


def fund_box(s=1.0):
    body = RoundedRectangle(corner_radius=0.08, width=0.62, height=0.55, fill_color="#1E293B", fill_opacity=1,
                            stroke_color=C_LIGHT, stroke_width=3)
    slot = Line(LEFT * 0.16, RIGHT * 0.16, stroke_color=C_LIGHT, stroke_width=4).move_to(body.get_top() + DOWN * 0.1)
    lab = am("ለመብራቱ", 18, color=C_LIGHT, weight=BOLD).next_to(body, UP, buff=0.08)
    g = VGroup(body, slot, lab).scale(s)
    g.shift(-np.array([0, body.get_bottom()[1], 0]))
    g.body = body
    return g


class Q08(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q8"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def set_onsets(self, c, markers):
        """this voice's pauses are not detectable: lock the kit's per-phrase beats to the narrator's words."""
        c.onsets = [self.at(c, m) for m in markers]

    # ------------------------------------------------------------------ the street
    def build_street(self, lamp_x=None, with_box=True):
        self.fund = ValueTracker(0)
        G = S["G"]
        lx = S["lamp_x"] if lamp_x is None else lamp_x
        lamp = street_lamp(S["ls"], 3.0).shift(np.array([lx, G, 0]))
        lamp.cone.add_updater(lambda m: m.set_fill(C_LIGHT, opacity=0.03 + 0.33 * self.fund.get_value()))
        lamp.bulb.add_updater(lambda m: m.set_fill(interpolate_color(ManimColor(DARK_BULB), ManimColor(C_LIGHT),
                                                                     float(np.clip(self.fund.get_value(), 0, 1)))))
        lamp.cone.set_z_index(-2)
        x0 = L["cx"] - (L["max_w"] / 2 if PORTRAIT else 6.4)
        x1 = L["cx"] + (L["max_w"] / 2 if PORTRAIT else 6.4)
        ground = Line([x0, G, 0], [x1, G, 0], stroke_color="#475569", stroke_width=5).set_z_index(-1)
        self.slots = list(np.linspace(S["xs"][0], S["xs"][1], 10))
        payers = VGroup(*[person(S["ps"], C_PAY).move_to([S["pay_in"] - 0.5 * k, G, 0], aligned_edge=DOWN)
                          for k in range(3)])
        riders = VGroup(*[person(S["ps"], C_FREE, walking=(k % 2 == 0)).move_to([S["ride_in"] + 0.5 * k, G, 0],
                                                                                 aligned_edge=DOWN)
                          for k in range(7)])
        box = fund_box(0.95 if PORTRAIT else 1.1).move_to(P(S["box"]), aligned_edge=DOWN) if with_box else VGroup()
        self.st = dict(lamp=lamp, ground=ground, payers=payers, riders=riders, box=box)
        return self.st

    def street_in(self, rt):
        st = self.st
        self.play(Create(st["ground"]), FadeIn(st["lamp"]), FadeIn(st["box"]), run_time=rt)

    def pay(self, rt=2.4, count=None):
        """the three payers walk to the box, each drops a coin, walk on to their spot; the lamp lights."""
        st = self.st
        box = st["box"]
        stops = [box.get_x() + 0.45 + 0.42 * k for k in range(3)]
        self.add(st["payers"])
        self.play(*[p.animate.set_x(x) for p, x in zip(st["payers"], stops)], run_time=rt * 0.35,
                  rate_func=rate_functions.linear)
        coins = VGroup(*[coin(0.6 if PORTRAIT else 0.75).move_to(p.get_top() + UP * 0.25) for p in st["payers"]])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(cn, scale=0.5) for cn in coins], lag_ratio=0.25), run_time=rt * 0.15)
        anims = [LaggedStart(*[cn.animate(path_arc=-1.0).move_to(box.body.get_top()).scale(0.4).set_opacity(0)
                               for cn in coins], lag_ratio=0.25),
                 self.fund.animate.set_value(1)]
        if count is not None:
            anims.append(count.animate.set_value(3))
        self.sfx("ding", -14, 0.2)
        self.play(*anims, run_time=rt * 0.25)
        self.remove(coins)
        self.play(*[p.animate.set_x(x) for p, x in zip(st["payers"], self.slots[:3])], run_time=rt * 0.25)

    def ride(self, rt=1.6, count=None):
        st = self.st
        self.add(st["riders"])
        anims = [p.animate.set_x(x) for p, x in zip(st["riders"], self.slots[3:])]
        if count is not None:
            anims.append(count.animate.set_value(10))
        self.play(*anims, run_time=rt, rate_func=rate_functions.ease_out_sine)

    def build_panel(self):
        self.n_pay = ValueTracker(0)
        self.n_use = ValueTracker(0)
        sz = S["ro_sz"]
        rp = VGroup(am("ከፋዮች", sz, color=C_PAY, weight=BOLD), lat("payers", sz - 10, color=DIM),
                    counter(self.n_pay, C_PAY, 2 * sz)).arrange(RIGHT, buff=0.14)
        ru = VGroup(am("ተጠቃሚዎች", sz, color=INK, weight=BOLD), lat("users", sz - 10, color=DIM),
                    counter(self.n_use, INK, 2 * sz)).arrange(RIGHT, buff=0.14)
        ros = VGroup(rp, ru).arrange(RIGHT if PORTRAIT else DOWN, aligned_edge=ORIGIN if PORTRAIT else LEFT,
                                     buff=0.5 if PORTRAIT else 0.3)   # LEFT with RIGHT would overlap the two
        fit(ros, L["max_w"] - 0.6)
        panel = SurroundingRectangle(ros, buff=0.22, corner_radius=0.14, color=DIM, stroke_width=2,
                                     fill_color=C_PANEL, fill_opacity=1)
        self.panel = VGroup(panel, ros).move_to(P(S["panel"]))
        self.rp, self.ru = rp, ru
        return self.panel

    def header(self, parts):
        h = VGroup(*parts).arrange(RIGHT, buff=0.2)
        fit(h)
        return h.move_to(P(S["head"]))

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        self.build_street()
        self.street_in(c.t(0.08))
        c.until(self.at(c, "ሶስት") - 0.2)
        self.pay(rt=2.2)
        c.until(self.at(c, "ሰባቱ") - 0.1)
        self.ride(rt=1.6)
        c.until(self.at(c, "ይህ") - 0.15)
        q = lat("?", 96 if PORTRAIT else 120, color=C_ACC, weight=BOLD)
        q.next_to(self.st["riders"], UP, buff=0.35 if PORTRAIT else 0.5)
        if not PORTRAIT:
            q.shift(UP * 0.4)
        self.sfx("boing", -10)
        self.play(FadeIn(q, scale=1.6), Indicate(self.st["riders"], color=C_FREE, scale_factor=1.06), run_time=0.5)
        self.play(Wiggle(q), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(*[m for k, m in self.st.items()], q)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("excludable",), "B": ("contributing",), "C": ("incentive",), "D": ("efficiently",)}

    def card_in(self):
        self.build_question(Q, highlight=("free rider problem",))
        for g in self.q_hl:
            g.set_color(C_FREE)

    def row_words(self, row, words):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def beat_opts(self, c, letters):
        for k in letters:
            c.until(self.at(c, {"A": "ኤ፣", "B": "ቢ፣", "C": "ሲ፣", "D": "ዲ፣"}[k]))
            row = self.opts["ABCD".index(k)]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            g = self.row_words(row, self.KEY[k])
            self.play(g.animate.set_color(C_KEY), Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_trap(self, c):
        A = self.opts[0]
        c.until(self.at(c, "ኤ ነው") - 0.1)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        c.until(self.at(c, "ቃሉ") - 0.1)
        w = self.row_words(A, ("excludable",))
        self.play(Circumscribe(w, color=C_ACC, buff=0.05), run_time=0.6)
        sz = 22 if PORTRAIT else 24
        word = lat("excludable ?", sz, color=C_KEY, weight=BOLD)
        chip = self.row_chip(0, [word], color=C_ACC, cover=0.6)
        self.sfx("pop", -12)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "ተገልብጧል") - 0.3)
        txt = chip[1][0]
        self.sfx("whoosh", -12)
        self.play(txt.animate.stretch(0.02, 0), run_time=0.22)
        new = lat("NON-excludable ⇄", sz, color=C_NX, weight=BOLD)
        new.scale_to_fit_height(txt.height).move_to(chip[0])
        if new.width > chip[0].width - 0.2:
            new.scale_to_fit_width(chip[0].width - 0.2)
        new.stretch(0.02, 0).set_z_index(13)
        self.remove(txt)
        self.add(new)
        self.play(new.animate.stretch(50, 0), chip[0].animate.set_stroke(C_NX), run_time=0.25)
        self.play(Wiggle(chip[0]), Wiggle(new), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ what a public good is
    def beat_public(self, c):
        head = self.header([lat("Public good", 34 if PORTRAIT else 40, color=C_LIGHT, weight=BOLD),
                            am("· የሕዝብ ዕቃ", 32 if PORTRAIT else 38, color=C_LIGHT, weight=BOLD)])
        lx = S["lamp_x"] - (0.0 if PORTRAIT else 1.6)
        self.build_street(lamp_x=lx, with_box=False)
        st = self.st
        self.fund.set_value(1)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(st["ground"]), FadeIn(st["lamp"]), run_time=c.t(0.08))
        G = S["G"]
        slots = np.linspace(S["xs"][0] - (0.0 if PORTRAIT else 1.6), S["xs"][1] - (0.0 if PORTRAIT else 1.6), 10)
        # 1) non-excludable: a ticket gate around a walker — the light still falls on them
        c.until(self.at(c, "ያልከፈለን") - 0.2)
        w = person(S["ps"], C_FREE).move_to([slots[-1] + 1.2, G, 0], aligned_edge=DOWN)
        self.play(w.animate.set_x(slots[-2]), run_time=0.5)
        bars = VGroup(*[Line([0, 0, 0], [0, 1.15 * S["ps"] / 0.9, 0], stroke_color=INK, stroke_width=4)
                        .move_to([slots[-2] + dx, G, 0], aligned_edge=DOWN) for dx in (-0.3, -0.1, 0.1, 0.3)])
        rail = Line(bars[0].get_top(), bars[-1].get_top(), stroke_color=INK, stroke_width=4)
        gate = VGroup(bars, rail).set_z_index(3)
        tk = lat("ticket?", 20 if PORTRAIT else 22, color=INK, weight=BOLD).next_to(gate, UP, buff=0.08)
        self.sfx("tick", -8)
        self.play(FadeIn(gate, shift=DOWN * 0.4), FadeIn(tk), run_time=0.4)
        self.play(Flash(w.get_top(), color=C_LIGHT, line_length=0.18, num_lines=10, flash_radius=0.3),
                  Indicate(st["lamp"].cone, color=C_LIGHT, scale_factor=1.0), run_time=0.5)
        xm = x_mark(r=0.16).next_to(tk, RIGHT, buff=0.08).set_z_index(5)
        p1 = pill(["non-excludable", "·", "መከልከል አይቻልም"], C_NX, 22 if PORTRAIT else 26)
        fit(p1, S["prop_w"])
        p1.move_to(P(S["props"][0]))
        self.sfx("wrong", -14)
        self.play(gate.animate.set_color(C_BAD), FadeIn(xm, scale=0.5), FadeIn(p1, shift=UP * 0.2), run_time=0.45)
        # 2) non-rival: more users, the same light each
        c.until(self.at(c, "የአንዱ") - 0.2)
        self.play(FadeOut(VGroup(gate, tk, xm)), w.animate.set_x(slots[0]), run_time=0.4)
        self.users = ValueTracker(1)
        sz = 24 if PORTRAIT else 28
        ru = VGroup(am("ተጠቃሚዎች", sz, color=INK, weight=BOLD),
                    counter(self.users, INK, 2 * sz)).arrange(RIGHT, buff=0.14)
        light_each = ValueTracker(100)
        rl = VGroup(am("ብርሃን ለእያንዳንዱ", sz, color=C_LIGHT, weight=BOLD),
                    VGroup(counter(light_each, C_LIGHT, 2 * sz), lat("%", sz, color=C_LIGHT, weight=BOLD)
                           ).arrange(RIGHT, buff=0.04)).arrange(RIGHT, buff=0.14)
        ros = VGroup(ru, rl).arrange(RIGHT if PORTRAIT else DOWN, aligned_edge=ORIGIN if PORTRAIT else LEFT,
                                     buff=0.4 if PORTRAIT else 0.2)
        p2 = pill(["non-rival", "·", "የአንዱ መጠቀም የሌላውን አይቀንስም"], C_NR, 22 if PORTRAIT else 26)
        fit(p2, S["prop_w"])
        p2.move_to(P(S["props"][1]))
        if PORTRAIT:
            ros.next_to(p1, DOWN, buff=0.25).set_x(L["cx"])
            p2.next_to(ros, DOWN, buff=0.25).set_x(L["cx"])
            fit(ros)
        else:
            ros.next_to(p2, DOWN, buff=0.3).align_to(p2, LEFT)
        self.play(FadeIn(ros, shift=UP * 0.15), run_time=0.35)
        more = VGroup(*[person(S["ps"], [C_FREE, C_PAY, INK][k % 3], walking=(k % 2 == 1))
                        .move_to([x, G, 0], aligned_edge=DOWN) for k, x in enumerate(slots[1:])])
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in more], lag_ratio=0.25),
                  self.users.animate.set_value(10), run_time=min(2.4, max(1.0, c.left(0.45))),
                  rate_func=rate_functions.linear)
        self.sfx("ding", -12)
        self.play(FadeIn(p2, shift=UP * 0.2), self.fund.animate.set_value(1.0), run_time=0.4)
        self.frozen(rl[1], Indicate(rl, color=C_LIGHT, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))

    def beat_examples(self, c):
        sz = 26 if PORTRAIT else 30
        items = [(street_lamp(0.55, 3.0), "የመንገድ መብራት", "street light", "የመንገድ"),
                 (defence(1.0), "የሀገር መከላከያ", "national defence", "የሀገር"),
                 (lighthouse(1.0), "የባሕር ዳርቻ መብራት", "lighthouse", "የባሕር")]
        cards = VGroup()
        for icon, amh, en, mk in items:
            icon.scale_to_fit_height(1.3 if PORTRAIT else 1.9)
            if isinstance(icon, VGroup) and hasattr(icon, "cone"):
                icon.cone.set_fill(C_LIGHT, opacity=0.35)
                icon.bulb.set_fill(C_LIGHT)
            lab = VGroup(am(amh, sz, color=C_LIGHT, weight=BOLD), lat(en, sz - 8, color=DIM)).arrange(DOWN, buff=0.06)
            ticks = VGroup(pill(["non-excludable ✓"], C_NX, 16 if PORTRAIT else 18),
                           pill(["non-rival ✓"], C_NR, 16 if PORTRAIT else 18)).arrange(DOWN, buff=0.08)
            if PORTRAIT:
                txt = VGroup(lab, ticks).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                inner = VGroup(icon, txt).arrange(RIGHT, buff=0.35)
                w, h = L["max_w"], 2.05
            else:
                inner = VGroup(icon, lab, ticks).arrange(DOWN, buff=0.2)
                w, h = 3.9, 4.6
            box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=C_LIGHT, stroke_width=2.5,
                                   fill_color=C_CARD, fill_opacity=1)
            fit(inner, w - 0.3)
            g = VGroup(box, inner.move_to(box))
            g.mk = mk
            cards.add(g)
        cards.arrange(DOWN if PORTRAIT else RIGHT, buff=0.25 if PORTRAIT else 0.35)
        cards.move_to([L["cx"], 1.75 if PORTRAIT else 0.35, 0])
        head = am("ምሳሌዎች · examples", 32 if PORTRAIT else 36, color=C_LIGHT, weight=BOLD).next_to(cards, UP, buff=0.25)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.06))
        for g in cards:
            c.until(self.at(c, g.mk) - 0.1)
            self.sfx("pop", -12)
            self.play(FadeIn(g, shift=UP * 0.25), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    # ------------------------------------------------------------------ the lamp: payers and free riders
    def beat_lamp(self, c, quick=False):
        self.build_street()
        panel = self.build_panel()
        st = self.st
        self.play(Create(st["ground"]), FadeIn(st["lamp"]), FadeIn(st["box"]), FadeIn(panel), run_time=c.t(0.06))
        self.pay(rt=1.6 if quick else 2.3, count=self.n_pay)
        self.n_use.set_value(3)
        self.frozen(self.ru, Indicate(self.ru, color=C_PAY, scale_factor=1.05), run_time=0.3)
        c.until(self.at(c, "ሰባት") - 0.1)
        self.ride(rt=1.3 if quick else 1.6, count=self.n_use)
        c.until(self.at(c, "እነዚህ") - 0.1)
        br = Brace(st["riders"], DOWN, buff=0.08, color=C_FREE)
        t = tag("free riders · ነጻ ተጠቃሚዎች", C_FREE, 20 if PORTRAIT else 24).next_to(br, DOWN, buff=0.06)
        if t.get_left()[0] < L["cx"] - L["max_w"] / 2:
            t.align_to(np.array([L["cx"] - L["max_w"] / 2, 0, 0]), LEFT)
        bp = Brace(st["payers"], UP, buff=0.08, color=C_PAY)      # above: the riders' tag needs the row below
        tp = tag("payers · ከፋዮች", C_PAY, 18 if PORTRAIT else 22).next_to(bp, UP, buff=0.06)
        if tp.get_left()[0] < L["cx"] - L["max_w"] / 2:
            tp.align_to(np.array([L["cx"] - L["max_w"] / 2, 0, 0]), LEFT)
        self.sfx("ding", -10)
        self.play(GrowFromCenter(br), FadeIn(t, shift=UP * 0.15), GrowFromCenter(bp), FadeIn(tp), run_time=0.5)
        self.play(Indicate(st["riders"], color=C_FREE, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))
        self.lamp_tags = VGroup(br, t, bp, tp)

    def build_bars(self):
        w = S["bar_w"]
        x0 = S["bars"][0] - w / 2
        y = S["bars"][1]
        sz = 22 if PORTRAIT else 24
        need = Rectangle(width=w, height=0.32, fill_color=C_LIGHT, fill_opacity=0.25, stroke_color=C_LIGHT,
                         stroke_width=2).move_to([x0 + w / 2, y + 0.3, 0])
        ln = am("የሚያስፈልግ · needed", sz, color=C_LIGHT, weight=BOLD).next_to(need, UP, buff=0.06).align_to(need, LEFT)

        def prov():
            f = max(0.002, self.fund.get_value())
            return Rectangle(width=w * f, height=0.32, fill_color=C_LIGHT, fill_opacity=1, stroke_width=0
                             ).move_to([x0 + w * f / 2, y - 0.42, 0])
        pb = always_redraw(prov)
        frame = Rectangle(width=w, height=0.32, stroke_color=DIM, stroke_width=2).move_to([x0 + w / 2, y - 0.42, 0])
        lp = am("የቀረበ · provided", sz, color=INK, weight=BOLD).next_to(frame, DOWN, buff=0.06).align_to(frame, LEFT)
        self.bars = VGroup(need, ln, frame, lp)
        self.pbar = pb
        return self.bars, pb

    def beat_dark(self, c):
        st = self.st
        bars, pb = self.build_bars()
        self.add(pb)
        self.play(FadeIn(bars), FadeIn(pb), self.lamp_tags.animate.set_opacity(0.35), run_time=c.t(0.06))
        qs = VGroup(*[lat("?", 30 if PORTRAIT else 36, color=C_PAY, weight=BOLD).next_to(p, UP, buff=0.08)
                      for p in st["payers"]])
        self.sfx("pop", -12)
        self.play(FadeIn(qs, shift=UP * 0.15), run_time=0.35)
        self.play(st["payers"].animate.set_color(DIM), FadeOut(qs), self.n_pay.animate.set_value(0),
                  self.fund.animate.set_value(0), run_time=max(1.0, c.run_until(self.at(c, "ለሁሉም"))),
                  rate_func=rate_functions.linear)
        self.play(st["payers"].animate.set_opacity(0.35), st["riders"].animate.set_opacity(0.35), run_time=0.4)
        c.until(self.at(c, "ስለዚህ") - 0.1)
        mf = tag("market failure", C_FAIL, 22 if PORTRAIT else 26)
        mf.next_to(bars, RIGHT if PORTRAIT else DOWN, buff=0.2)
        if PORTRAIT:
            mf.next_to(bars, UP, buff=0.12).align_to(bars, RIGHT)
        else:
            mf.next_to(self.bars[3], DOWN, buff=0.15).align_to(bars, LEFT)
        self.sfx("wrong", -12)
        self.play(FadeIn(mf, scale=1.3), Indicate(self.bars[2], color=C_FAIL, scale_factor=1.05), run_time=0.5)
        self.play(Wiggle(mf), run_time=max(1 / 30, c.left(0.6)))
        self.mf = mf

    def beat_gov(self, c):
        st = self.st
        gv = gov_building(S["gs"]).move_to(P(S["gov"]))
        gl = tag("መንግሥት · government", C_GOV, 18 if PORTRAIT else 22, fg=WHITE).next_to(gv, DOWN if PORTRAIT else UP,
                                                                                    buff=0.08)
        if PORTRAIT:
            gl.next_to(gv, LEFT, buff=0.15)
        self.sfx("whoosh", -10)
        self.play(FadeOut(self.panel), FadeOut(self.mf), FadeOut(self.lamp_tags), FadeIn(gv, shift=DOWN * 0.3),
                  FadeIn(gl), run_time=c.t(0.12))
        ppl = VGroup(*st["payers"], *st["riders"])
        c.until(self.at(c, "የሕዝብ") - 0.3)
        coins = VGroup(*[coin(0.5 if PORTRAIT else 0.6).move_to(p.get_top() + UP * 0.22) for p in ppl])
        self.play(ppl.animate.set_opacity(1), st["payers"].animate.set_color(C_PAY),
                  LaggedStart(*[FadeIn(cn, scale=0.5) for cn in coins], lag_ratio=0.06), run_time=0.5)
        self.sfx("ding", -14)
        self.play(LaggedStart(*[cn.animate(path_arc=-0.8).move_to(gv).scale(0.5).set_opacity(0) for cn in coins],
                              lag_ratio=0.05), run_time=0.9)
        self.remove(coins)
        tx = tag("tax · ግብር", C_GOV, 20 if PORTRAIT else 24, fg=WHITE)
        bulb = st["lamp"].bulb.get_center()
        tx.move_to((gv.get_center() + bulb) / 2 + UP * 0.35)
        arr = Arrow(gv.get_left() if not PORTRAIT else gv.get_bottom(), bulb + RIGHT * 0.25, color=C_GOV,
                    stroke_width=6, buff=0.15)
        self.play(GrowArrow(arr), FadeIn(tx, scale=1.2), self.fund.animate.set_value(1), run_time=max(0.6, c.left(0.5)))
        self.wait(max(1 / 30, c.left(0.5)))

    # ------------------------------------------------------------------ after the reveal
    WHY = [("A", "ኤ ስህተት", "non-excludable ናቸው"), ("C", "ሲ ተቃራኒው", "ተቃራኒው · ላለመክፈል ይፈልጋሉ"),
           ("D", "ዲ ደግሞ", "ገበያው ይወድቃል (market failure)")]

    def beat_why(self, c):
        tg = getattr(self, "answer_tag", None)
        if tg is not None:
            box = self.opts[self.answer_k][0]
            if not (tg.get_top()[1] <= box.get_top()[1] + 0.01):
                self.play(FadeOut(tg), run_time=0.2)
        for k, mk, txt in self.WHY:
            c.until(self.at(c, mk) - 0.05)
            i = "ABCD".index(k)
            col = {"A": C_NX, "C": C_PAY, "D": C_FAIL}[k]
            chip = self.row_chip(i, [am(txt, 22 if PORTRAIT else 24, color=col, weight=BOLD)], C_BAD, cover=0.6)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))

    def chain(self, size, vertical=False):
        def node(top, sub, col):
            t = VGroup(lat(top, size, color=col, weight=BOLD), am(sub, size - 8, color=DIM)).arrange(DOWN, buff=0.05)
            return t
        n1 = node("non-excludable", "መከልከል አይቻልም", C_NX)
        n2 = node("free rider", "ሳይከፍል የሚጠቀም", C_FREE)
        n3 = node("market failure", "ገበያው በቂ አያቀርብም", C_FAIL)
        arrs = [Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=INK, stroke_width=6) if vertical else
                Arrow(LEFT * 0.35, RIGHT * 0.35, buff=0, color=INK, stroke_width=6) for _ in range(2)]
        g = VGroup(n1, arrs[0], n2, arrs[1], n3).arrange(DOWN if vertical else RIGHT, buff=0.2)
        return g

    def beat_tip(self, c):
        f = 30 if PORTRAIT else 34
        g = self.chain(f, vertical=PORTRAIT)
        card = self.card("የፈተና ምክር", [g])
        box, content = card
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ነጻ ተጠቃሚ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(g[2], shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ምክንያቱ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(g[0], shift=RIGHT * 0.2), GrowArrow(g[1]), run_time=0.45)
        self.play(GrowArrow(g[3]), FadeIn(g[4], shift=LEFT * 0.2), run_time=0.45)
        self.play(Indicate(g[2], color=C_FREE, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_tip(self, c):
        g = self.chain(30, vertical=True)
        card = self.card("አስታውሱ", [g])
        box, content = card
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "መከልከል") - 0.1)
        self.play(FadeIn(g[0], shift=DOWN * 0.2), run_time=0.4)
        c.until(self.at(c, "ነጻ") - 0.2)
        self.play(GrowArrow(g[1]), FadeIn(g[2], shift=DOWN * 0.2), run_time=0.4)
        self.play(GrowArrow(g[3]), FadeIn(g[4], shift=DOWN * 0.2), run_time=0.4)
        self.wait(max(1 / 30, c.left(0.3)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["non-excludable → free riders", "ገበያው በቂ አያቀርብም (market failure)", "መንግሥት በግብር (tax) ያቀርባል"]


# =============================================================== YouTube 16:9
class YouTube(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.drop(self.hook, rt=c.t(0.06))
            self.beat_brand(c, frac=0.6)
        self.card_in()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.45))
            self.play(Circumscribe(self.q_hl, color=C_FREE, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("public") as c:
            self.clear(c.t(0.05))
            self.beat_public(c)
        with self.cue("examples") as c:
            self.clear(c.t(0.05))
            self.beat_examples(c)
        with self.cue("lamp") as c:
            self.clear(c.t(0.05))
            self.beat_lamp(c)
        with self.cue("dark") as c:
            self.beat_dark(c)
        with self.cue("gov") as c:
            self.beat_gov(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ነጻ ተጠቃሚዎች", "ገበያው", "መንግሥት"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 9, "Positive externality — የትኛው ነው?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q08):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.card_in()
        with self.cue("tt_q") as c:
            self.drop(self.hook, rt=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.07))
            self.play(Circumscribe(self.q_hl, color=C_FREE, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_lamp") as c:
            self.clear(c.t(0.04))
            self.beat_lamp(c, quick=True)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.08))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 9", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
