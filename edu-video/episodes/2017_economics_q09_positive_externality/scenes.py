"""2017 E.C. Economics · Question 9 — which one represents a positive externality?  (answer C; no key, textbook)

An externality is an unpaid effect of an activity on a third party who is not part of the decision. If the third
party gains it is positive, if it loses it is negative. A vaccination programme protects the vaccinated AND cuts
transmission, so unvaccinated neighbours are protected for free (herd immunity) → positive. Loud music (the trap:
nice for the player, but neighbours lose sleep), smoking in public (second-hand smoke) and overgrazing the common
pasture (tragedy of the commons) all put a cost on others → negative.
The pictures:
    hook: a house blasting music between two neighbours — "+" for the player, "?" for the neighbours.
    definition: the decision maker's house, a dashed "third party" zone, an effect arrow into it, a crossed coin
    (unpaid); the arrow turns green (+, benefit → positive) then red (−, cost → negative).
    herd immunity: 10 people, 8 get a shield bubble (live counter 0 → 8); a virus slips in between the rows and
    bounces off every bubble, so the 2 unvaccinated in the middle stay healthy; a "0 ብር" coin over each turns into a
    "+" (unpaid benefit 0 → 2 people). Numbers 10 / 8 / 2 are chosen for the demo.
    market: S = MC, MPB (private demand) and MSB = MPB + external benefit; the market stops at Q_m = 5 where the
    social optimum is Q* = 6.25 (under-production triangle); a subsidy equal to the external benefit shifts S down
    and the equilibrium slides to Q*.
Colours: positive / benefit emerald · negative / cost rose · third party fuchsia · vaccination / shield sky ·
virus orange · market under-production pink · government / subsidy indigo · option key words peach.
The define, sign, subsidy, why and tip beats appear only in the 16:9 cut (landscape layout only).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (bare_ground, cigarette, coin, cow, gov_building, house, music_note, person,  # noqa: E402
                        shield_icon, sound_waves, speaker, syringe, virus)

Q = json.loads((HERE / "script.json").read_text())["question"]

C_POS = "#34D399"      # positive / benefit — emerald
C_NEG = "#FB7185"      # negative / cost — rose
C_THIRD = "#F0ABFC"    # third party — fuchsia
C_VAX = "#38BDF8"      # vaccination / shield — sky
C_VIR = "#F97316"      # virus — orange
C_GAP = "#F472B6"      # under-production — pink
C_GOV = "#818CF8"      # government / subsidy — indigo
C_KEY = "#FDBA74"      # option key words / music — peach
C_S = "#FDBA74"        # supply = marginal cost — peach
C_MPB = "#CBD5E1"      # private benefit (demand) — slate

_vs.SUB_COLOURS += [(r"[Pp]ositive", C_POS), (r"[Nn]egative", C_NEG), (r"third party", C_THIRD),
                    (r"herd immunity", C_VAX), (r"subsidy", C_GOV), (r"second-hand smoke", C_NEG),
                    (r"tragedy of the commons", C_NEG), (r"\bbenefit\b", C_POS), (r"\bcost\b", C_NEG)]

if PORTRAIT:
    S = dict(G=-0.6, hx=(-2.6, -0.3, 2.0), hs=0.95, ps=0.95, title_y=3.4,
             gx=list(np.linspace(-2.9, 2.3, 5)), rows=(2.6, 0.4), gps=0.95, head_y=5.0, panel=(-0.3, -1.25),
             ro=26)
else:
    S = dict(G=-1.0, hx=(-5.0, 0.0, 5.0), hs=1.55, ps=1.45, title_y=3.0,
             gx=list(np.linspace(-6.0, -0.4, 5)), rows=(0.6, -1.75), gps=1.25, head_y=3.3, panel=(3.85, 0.35),
             ro=30)


def P(*xy):
    return np.array([xy[0], xy[1], 0.0])


def is_am(text):
    return any(0x1200 <= ord(ch) <= 0x139F for ch in text)


def txt(text, size, color=INK, weight=BOLD):
    return (am if is_am(text) else lat)(text, size, color=color, weight=weight)


def tag(text, color, size=24, fg=BG):
    t = txt(text, size, fg)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=t.height + 0.2, fill_color=color,
                           fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def pill(parts, color, size=24, fill=BG):
    items = [p if isinstance(p, Mobject) else txt(p, size, color) for p in parts]
    t = VGroup(*items).arrange(RIGHT, buff=0.14)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.26, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, t.move_to(box))


def counter(tracker, color, size):
    """a live whole number whose digits keep their z-index after every rebuild."""
    num = DecimalNumber(tracker.get_value(), num_decimal_places=0, font_size=size, color=color)

    def upd(m):
        m.set_value(tracker.get_value())
        for sub in m.get_family():
            sub.set_z_index(20)
    num.add_updater(upd)
    return num


def icon(kind, h):
    """small option pictures: loud music, smoking, vaccination, overgrazing."""
    if kind == "music":
        sp = speaker(1.0)
        g = VGroup(sp, sound_waves(1.0).next_to(sp, RIGHT, buff=0.02),
                   music_note(1.0).next_to(sp, UR, buff=-0.05).shift(RIGHT * 0.25))
    elif kind == "smoke":
        g = cigarette(1.0)
    elif kind == "vax":
        g = syringe(1.0)
    else:
        cw = cow(1.0)
        g = VGroup(bare_ground(1.5).move_to(cw.get_bottom() + DOWN * 0.04), cw)
    return g.scale_to_fit_height(h)


class Q09(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Economics · Q9"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    def set_onsets(self, c, markers):
        """the detector finds one onset per cue: lock the kit's per-phrase beats to the narrator's words."""
        c.onsets = [self.at(c, m) for m in markers]

    def wait_rest(self, c, frac=0.3):
        self.wait(max(1 / 30, c.left(frac)))

    # ------------------------------------------------------------------ hook: loud music — positive?
    def build_block(self):
        G, s = S["G"], S["hs"]
        hs = VGroup(*[house(s).move_to(P(x, G), aligned_edge=DOWN) for x in S["hx"]])
        x0 = L["cx"] - (L["max_w"] / 2 + 0.1 if PORTRAIT else 6.6)
        x1 = L["cx"] + (L["max_w"] / 2 + 0.1 if PORTRAIT else 6.6)
        ground = Line(P(x0, G), P(x1, G), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        mid = S["hx"][1]
        sp = speaker(0.62 * s).move_to(P(mid + 1.05 * s, G), aligned_edge=DOWN)
        player = person(S["ps"], INK).move_to(P(mid - 1.15 * s, G), aligned_edge=DOWN)
        dx = 0.0 if PORTRAIT else 1.75
        nbrs = VGroup(person(S["ps"], C_THIRD).move_to(P(S["hx"][0] + dx, G), aligned_edge=DOWN),
                      person(S["ps"], C_THIRD).move_to(P(S["hx"][2] - dx, G), aligned_edge=DOWN)).set_z_index(3)
        player.set_z_index(3)
        return dict(houses=hs, ground=ground, sp=sp, player=player, nbrs=nbrs)

    def notes_burst(self, B, rt, n=6):
        src = B["sp"].get_top() + UP * 0.1
        notes = VGroup(*[music_note(0.8 * S["hs"]).move_to(src) for _ in range(n)])
        targets = []
        for k in range(n):
            nb = B["nbrs"][k % 2]
            targets.append(nb.get_top() + UP * (0.35 + 0.25 * (k // 2)) + RIGHT * (0.25 * ((k // 2) - 1)))
        self.add(notes)
        self.play(LaggedStart(*[nt.animate(path_arc=0.6 if k % 2 == 0 else -0.6).move_to(tg).set_opacity(0.0)
                                for k, (nt, tg) in enumerate(zip(notes, targets))], lag_ratio=0.18),
                  run_time=rt, rate_func=rate_functions.linear)
        self.remove(notes)

    def beat_hook(self, c):
        B = self.build_block()
        waves = VGroup(sound_waves(S["hs"]).next_to(B["sp"], RIGHT, buff=0.02),
                       sound_waves(S["hs"], side=LEFT).next_to(B["player"], LEFT, buff=0.1).shift(UP * 0.2))
        self.sfx("whoosh", -10)
        self.play(Create(B["ground"]), FadeIn(B["houses"], shift=UP * 0.2), FadeIn(B["sp"]), FadeIn(B["player"]),
                  FadeIn(B["nbrs"]), run_time=c.t(0.1))
        self.play(FadeIn(waves), run_time=0.25)
        self.notes_burst(B, rt=1.2)
        c.until(self.at(c, "ለከፋቹ") - 0.1)
        plus = lat("+", 80 if PORTRAIT else 96, color=C_POS, weight=BOLD).next_to(B["player"], UP, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(plus, scale=1.5), Wiggle(waves[0]), run_time=0.45)
        self.notes_burst(B, rt=max(0.6, min(1.3, c.run_until(self.at(c, "ታዲያ")) - 0.1)))
        c.until(self.at(c, "ታዲያ") - 0.1)
        qs = VGroup(*[lat("?", 72 if PORTRAIT else 84, color=C_ACC, weight=BOLD).next_to(nb, UP, buff=0.15)
                      for nb in B["nbrs"]])
        self.sfx("boing", -10)
        self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in qs], lag_ratio=0.3), run_time=0.5)
        if PORTRAIT:
            title = VGroup(lat("Positive", 60, color=C_POS, weight=BOLD),
                           VGroup(lat("externality", 52, color=INK, weight=BOLD),
                                  lat("?", 64, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15)
                           ).arrange(DOWN, buff=0.12)
        else:
            title = VGroup(lat("Positive", 66, color=C_POS, weight=BOLD), lat("externality", 66, weight=BOLD),
                           lat("?", 76, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.25)
        fit(title)
        title.move_to(P(L["cx"], S["title_y"]))
        c.until(self.at(c, "አዎንታዊ") - 0.15)
        self.play(FadeIn(title, shift=DOWN * 0.25), run_time=0.45)
        self.play(Wiggle(title[-1]), *[Wiggle(q) for q in qs], run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(*B.values(), waves, plus, qs, title)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("loud", "music"), "B": ("Smoking",), "C": ("Vaccination",), "D": ("Overgrazing",)}

    def card_in(self):
        self.build_question(Q, highlight=("positive externality",))
        for g in self.q_hl:
            g.set_color(C_POS)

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
        self.wait_rest(c)

    def beat_trap(self, c):
        A = self.opts[0]
        c.until(self.at(c, "ኤ ነው") - 0.1)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        c.until(self.at(c, "ሙዚቃው") - 0.1)
        sz = 22 if PORTRAIT else 24
        ic = icon("music", 0.4)
        chip = self.row_chip(0, [ic, lat("+", sz + 8, color=C_POS, weight=BOLD), am("ለከፋቹ ደስ ይላል", sz, color=C_POS,
                                                                                    weight=BOLD)],
                             color=C_ACC)
        self.sfx("pop", -12)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.4)
        c.until(self.at(c, "በሌሎች") - 0.3)
        chip2 = self.row_chip(0, [lat("+", sz + 8, color=C_POS, weight=BOLD), am("ለከፋቹ", sz, color=C_POS, weight=BOLD),
                                  lat("·", sz, color=DIM), am("ለጎረቤቶች", sz, color=C_THIRD, weight=BOLD),
                                  lat("?", sz + 8, color=C_ACC, weight=BOLD)], color=C_THIRD)
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        self.play(Circumscribe(chip2[1][3], color=C_THIRD, buff=0.06), run_time=max(0.3, c.left(0.6)))

    # ------------------------------------------------------------------ definition: the third party (16:9 only)
    def header(self, parts, y=None):
        h = VGroup(*parts).arrange(RIGHT, buff=0.2)
        fit(h)
        return h.move_to(P(L["cx"], S["head_y"] if y is None else y))

    def beat_define(self, c):
        G = -0.4
        head = self.header([lat("Externality", 40, color=INK, weight=BOLD), am("· ውጫዊ ተጽዕኖ", 38, weight=BOLD)])
        act_h = house(1.15).move_to(P(-5.0, G), aligned_edge=DOWN)
        actor = person(1.15, INK).move_to(P(-3.35, G), aligned_edge=DOWN).set_z_index(3)
        ground = Line(P(-6.6, G), P(6.6, G), stroke_color="#475569", stroke_width=5).set_z_index(-1)
        a_lab = am("ድርጊቱን የሚፈጽም", 24, color=DIM, weight=BOLD).move_to(P(-4.4, G - 0.38))
        tp_h = VGroup(house(1.0).move_to(P(2.3, G), aligned_edge=DOWN), house(1.0).move_to(P(4.85, G), aligned_edge=DOWN))
        tp_p = VGroup(person(1.0, C_THIRD).move_to(P(3.6, G), aligned_edge=DOWN),
                      person(1.0, C_THIRD).move_to(P(6.15, G), aligned_edge=DOWN)).set_z_index(3)
        zone = RoundedRectangle(corner_radius=0.3, width=5.55, height=2.75).move_to(P(3.85, G + 1.05))
        zone = DashedVMobject(zone.set_stroke(C_THIRD, 4), num_dashes=40)
        z_lab = VGroup(lat("third party", 30, color=C_THIRD, weight=BOLD),
                       am("· ሦስተኛ ወገን", 30, color=C_THIRD, weight=BOLD)).arrange(RIGHT, buff=0.15)
        z_lab.next_to(zone, UP, buff=0.12)
        self.play(FadeIn(head, shift=DOWN * 0.2), Create(ground), FadeIn(act_h), FadeIn(actor), run_time=c.t(0.08))
        c.until(self.at(c, "በድርጊቱ") - 0.1)
        self.play(FadeIn(a_lab, shift=UP * 0.1), Indicate(actor, color=C_ACC, scale_factor=1.08), run_time=0.5)
        c.until(self.at(c, "ሦስተኛ") - 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(tp_h, shift=UP * 0.2), FadeIn(tp_p, shift=UP * 0.2), Create(zone), FadeIn(z_lab),
                  run_time=0.7)
        c.until(self.at(c, "የሚደርስ") - 0.2)
        arr = CurvedArrow(P(-2.75, G + 1.45), P(0.9, G + 1.45), angle=-PI / 3, color=INK, stroke_width=7, tip_length=0.3)
        arr.set_z_index(4)
        e_lab = VGroup(am("ተጽዕኖ", 26, weight=BOLD), lat("effect", 20, color=DIM)).arrange(RIGHT, buff=0.12)
        e_lab.move_to(P(-0.92, G + 2.4))
        self.sfx("whoosh", -12)
        self.play(Create(arr), FadeIn(e_lab), run_time=0.6)
        c.until(self.at(c, "ያልተከፈለበት") - 0.15)
        cn = coin(1.5)
        xm = x_mark(r=0.2).move_to(cn.get_corner(DR)).set_z_index(6)
        pay = VGroup(VGroup(cn, xm), am("ክፍያ የለም", 24, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.15)
        pay.move_to(P(-0.92, G + 0.9))
        self.sfx("wrong", -14)
        self.play(FadeIn(pay[0], scale=0.6), FadeIn(pay[1], shift=LEFT * 0.1), run_time=0.45)
        self.play(Wiggle(pay[0]), run_time=max(0.3, c.left(0.6)))
        self.dfn = dict(arr=arr, tp_p=tp_p, G=G)

    def beat_sign(self, c):
        D = self.dfn
        arr, tp = D["arr"], D["tp_p"]
        pos = pill([lat("+", 34, color=C_POS, weight=BOLD), am("ይጠቀማል", 26, color=C_POS, weight=BOLD),
                    lat("→ positive", 26, color=C_POS, weight=BOLD)], C_POS)
        neg = pill([lat("−", 34, color=C_NEG, weight=BOLD), am("ይጎዳል", 26, color=C_NEG, weight=BOLD),
                    lat("→ negative", 26, color=C_NEG, weight=BOLD)], C_NEG)
        pos.move_to(P(-3.2, D["G"] - 1.2))
        neg.move_to(P(3.2, D["G"] - 1.2))
        marks_p = VGroup(*[lat("+", 56, color=C_POS, weight=BOLD).next_to(p, UP, buff=0.1) for p in tp])
        marks_n = VGroup(*[lat("−", 56, color=C_NEG, weight=BOLD).next_to(p, UP, buff=0.1) for p in tp])
        c.until(self.at(c, "ከተጠቀመ") - 0.15)
        self.sfx("ding", -12)
        self.play(arr.animate.set_color(C_POS), LaggedStart(*[FadeIn(m, scale=1.5) for m in marks_p], lag_ratio=0.2),
                  run_time=0.55)
        c.until(self.at(c, "አዎንታዊ") - 0.15)
        self.play(FadeIn(pos, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ከተጎዳ") - 0.15)
        self.sfx("wrong", -14)
        self.play(arr.animate.set_color(C_NEG), *[ReplacementTransform(a, b) for a, b in zip(marks_p, marks_n)],
                  pos.animate.set_opacity(0.55), run_time=0.55)
        c.until(self.at(c, "አሉታዊ") - 0.15)
        self.play(FadeIn(neg, shift=UP * 0.2), run_time=0.4)
        self.wait_rest(c)

    # ------------------------------------------------------------------ herd immunity grid
    def build_grid(self):
        ps = S["gps"]
        r = 0.5 * ps + 0.05
        people = VGroup()
        for fy in S["rows"]:
            for x in S["gx"]:
                people.add(person(ps, INK).move_to(P(x, fy), aligned_edge=DOWN))
        people.set_z_index(3)
        self.unv = [2, 7]
        bubbles, shields = {}, VGroup()
        for k, p in enumerate(people):
            if k in self.unv:
                continue
            b = Circle(radius=r, stroke_color=C_VAX, stroke_width=3, fill_color=C_VAX, fill_opacity=0.13
                       ).move_to(p.get_center())
            sh = shield_icon(0.42 * ps).move_to(p.get_center() + RIGHT * r * 0.68 + UP * r * 0.5).set_z_index(4)
            bubbles[k] = b
            shields.add(sh)
        self.people, self.bubbles, self.shields, self.r = people, bubbles, shields, r
        head = self.header([lat("Herd immunity", 38 if PORTRAIT else 40, color=C_VAX, weight=BOLD),
                            am("· የጋራ መከላከያ", 34 if PORTRAIT else 38, color=C_VAX, weight=BOLD)])
        self.grid_head = head
        # live panel
        sz = S["ro"]
        self.n_vax = ValueTracker(0)
        self.n_free = ValueTracker(0)
        r1 = VGroup(am("ተከትበዋል", sz, color=C_VAX, weight=BOLD), lat("vaccinated", sz - 10, color=DIM),
                    counter(self.n_vax, C_VAX, 2 * sz), lat("/ 10", sz, color=DIM, weight=BOLD)).arrange(RIGHT, buff=0.14)
        r2 = VGroup(am("ያልተከተቡ", sz, color=C_THIRD, weight=BOLD), lat("not vaccinated", sz - 10, color=DIM),
                    lat("2", 2 * sz, color=C_THIRD, weight=BOLD)).arrange(RIGHT, buff=0.14)
        r3 = VGroup(am("ያልተከፈለበት ጥቅም", sz, color=C_POS, weight=BOLD), counter(self.n_free, C_POS, 2 * sz),
                    am("ሰዎች", sz, color=C_POS, weight=BOLD)).arrange(RIGHT, buff=0.14)
        rows = VGroup(r1, r2, r3).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit(rows, L["max_w"] - 0.6 if PORTRAIT else 6.0)
        box = SurroundingRectangle(rows, buff=0.25, corner_radius=0.14, color=DIM, stroke_width=2,
                                   fill_color=C_PANEL, fill_opacity=1)
        panel = VGroup(box, rows).move_to(P(*S["panel"]))
        self.panel, self.pr = panel, (r1, r2, r3)
        return people

    def grid_in(self, rt):
        self.play(FadeIn(self.grid_head, shift=DOWN * 0.2), LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in self.people],
                                                                        lag_ratio=0.06),
                  FadeIn(self.panel[0]), FadeIn(self.pr[0]), run_time=rt)

    def vaccinate(self, rt):
        bs = [self.bubbles[k] for k in sorted(self.bubbles)]
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bs], lag_ratio=0.1),
                  LaggedStart(*[FadeIn(s, scale=0.5) for s in self.shields], lag_ratio=0.1),
                  *[self.people[k].animate.set_color(C_THIRD) for k in self.unv],
                  self.n_vax.animate.set_value(8), run_time=rt, rate_func=rate_functions.linear)

    def virus_attack(self, total):
        ps = S["gps"]
        cy = [fy + 0.5 * ps for fy in S["rows"]]
        gap = (cy[0] + cy[1]) / 2
        vr = virus(0.85 * ps).move_to(P(S["gx"][0] - 1.35, gap)).set_z_index(6)
        rv = 0.31 * 0.85 * ps
        order = [0, 5, 1, 6]
        each = max(0.3, (total - 0.9) / len(order))
        self.play(FadeIn(vr, scale=0.5), run_time=0.3)
        for k in order:
            b = self.bubbles[k]
            bc = b.get_center()
            v = vr.get_center()
            d = (v - bc) / max(1e-6, np.linalg.norm(v - bc))
            hit = bc + d * (self.r + rv)
            self.play(vr.animate.move_to(hit + RIGHT * 0.3 * (k in (1, 6))), run_time=each * 0.55,
                      rate_func=rate_functions.ease_in_quad)
            self.sfx("tick", -12)
            self.play(vr.animate.shift(d * 0.4 + RIGHT * 0.25), b.animate.set_stroke(WHITE, 6),
                      run_time=each * 0.45, rate_func=rate_functions.ease_out_quad)
            b.set_stroke(C_VAX, 3)
        xm = x_mark(r=0.18).move_to(vr).set_z_index(7)
        self.sfx("wrong", -16)
        self.play(FadeIn(xm, scale=0.5), vr.animate.scale(0.3).set_opacity(0), run_time=0.35)
        self.play(FadeOut(xm), run_time=0.25)
        self.remove(vr)

    def protect(self, rt):
        rings = VGroup(*[DashedVMobject(Circle(radius=self.r + 0.05, stroke_color=C_POS, stroke_width=4),
                                        num_dashes=18).move_to(self.people[k].get_center()) for k in self.unv])
        self.sfx("ding", -12)
        self.play(Create(rings), FadeIn(self.pr[1], shift=UP * 0.15), run_time=rt)
        self.rings = rings

    def free_ride(self, rt1, quick=False):
        """a '0 ብር' coin over each unvaccinated person, then a '+' — unpaid benefit 0 → 2."""
        ps = S["gps"]
        coins = VGroup(*[coin(1.5 * ps, mark="0 ብር").next_to(self.people[k], UP, buff=0.12) for k in self.unv])
        for cn in coins:
            cn.set_z_index(8)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(cn, scale=0.5) for cn in coins], lag_ratio=0.2), run_time=rt1)
        return coins

    def benefit(self, coins, rt):
        pluses = VGroup(*[lat("+", 64 if PORTRAIT else 72, color=C_POS, weight=BOLD).move_to(cn) for cn in coins])
        self.sfx("ding", -12)
        self.play(*[ReplacementTransform(a, b) for a, b in zip(coins, pluses)], FadeIn(self.pr[2], shift=UP * 0.15),
                  self.n_free.animate.set_value(2), run_time=rt)
        return pluses

    def beat_vaccine(self, c):
        self.build_grid()
        self.grid_in(c.t(0.1))
        c.until(self.at(c, "ስምንቱ") - 0.1)
        self.vaccinate(1.1)
        c.until(self.at(c, "በሽታው") - 0.3)
        self.virus_attack(max(1.6, min(2.6, c.run_until(self.at(c, "ያልተከተቡት")) - 0.1)))
        c.until(self.at(c, "ያልተከተቡት") - 0.1)
        self.protect(0.6)
        self.frozen(self.pr[1], Indicate(VGroup(*[self.people[k] for k in self.unv]), color=C_POS, scale_factor=1.08),
                    run_time=max(1 / 30, c.left(0.6)))

    def beat_free(self, c):
        coins = self.free_ride(0.45)
        c.until(self.at(c, "ግን") - 0.1)
        self.pluses = self.benefit(coins, 0.6)
        c.until(self.at(c, "ይህ ነው") - 0.15)
        arrs = VGroup()
        for k in self.unv:
            for j in (k - 1, k + 1):
                b = self.bubbles[j]
                d = np.sign(self.people[k].get_x() - b.get_x())
                arrs.add(Arrow(b.get_center() + RIGHT * d * (self.r - 0.1), self.people[k].get_center() - RIGHT * d * 0.2,
                               buff=0, color=C_POS, stroke_width=5, max_tip_length_to_length_ratio=0.45).set_z_index(9))
        pe = tag("+  positive externality", C_POS, 30)
        pe.next_to(self.panel, DOWN, buff=0.35)
        self.sfx("sparkle", -10)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.12), FadeIn(pe, scale=1.2), run_time=0.7)
        self.play(Wiggle(pe), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_vaccine(self, c):
        self.build_grid()
        self.grid_in(0.5)
        self.vaccinate(0.8)
        self.virus_attack(max(1.2, c.run_until(self.at(c, "ያልተከተቡት")) - 0.05))
        c.until(self.at(c, "ያልተከተቡት") - 0.1)
        self.protect(0.5)
        coins = self.free_ride(0.4)
        c.until(self.at(c, "ሳይከፍሉ") - 0.1)
        self.benefit(coins, 0.5)
        self.frozen(self.pr[2], Indicate(self.pr[2], color=C_POS, scale_factor=1.05), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ the market: MSB > MPB → under-production (16:9)
    def beat_subsidy(self, c):
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 10.5, 10.5], x_length=6.4, y_length=4.6,
                  axis_config=dict(color=DIM, stroke_width=3, include_ticks=False, tip_length=0.2, tip_width=0.2))
        ax.move_to(P(2.55, 0.45))
        f = 24
        ylab = lat("P", f, weight=BOLD).next_to(ax.c2p(0, 10.5), LEFT, buff=0.15)
        xlab = VGroup(lat("Q", f, weight=BOLD), am("ክትባት", f - 4, color=DIM)).arrange(RIGHT, buff=0.1)
        xlab.next_to(ax.c2p(10, 0), DOWN, buff=0.12).align_to(ax.c2p(10, 0), RIGHT)
        s = ValueTracker(0)
        mpb = Line(ax.c2p(0, 9), ax.c2p(10, 1), color=C_MPB, stroke_width=6).set_z_index(3)
        msb = Line(ax.c2p(1.25, 10), ax.c2p(10, 3), color=C_POS, stroke_width=6).set_z_index(3)
        ghost = DashedLine(ax.c2p(0, 1), ax.c2p(10, 9), color=C_S, stroke_width=3, dash_length=0.1).set_z_index(2)

        def sup():
            v = s.get_value()
            q0 = max(0.0, (v - 1) / 0.8)
            col = interpolate_color(ManimColor(C_S), ManimColor(C_GOV), min(1.0, v / 0.6))
            return Line(ax.c2p(q0, 1 - v + 0.8 * q0), ax.c2p(10, 9 - v), color=col, stroke_width=6).set_z_index(4)
        sline = always_redraw(sup)
        l_mpb = VGroup(lat("MPB", f, color=C_MPB, weight=BOLD), am("የግል ጥቅም", f - 6, color=C_MPB)
                       ).arrange(DOWN, buff=0.04).next_to(ax.c2p(10, 1), UP, buff=0.12).shift(LEFT * 0.2)
        l_msb = VGroup(lat("MSB", f, color=C_POS, weight=BOLD), am("የማኅበረሰብ ጥቅም", f - 6, color=C_POS)
                       ).arrange(DOWN, buff=0.04).next_to(ax.c2p(9.2, 3.64), UP, buff=0.1)
        l_s = VGroup(lat("S", f, color=C_S, weight=BOLD), am("ወጪ", f - 6, color=C_S)
                     ).arrange(DOWN, buff=0.04).next_to(ax.c2p(10, 9), RIGHT, buff=0.12)
        qe = lambda: (8 + s.get_value()) / 1.6   # noqa: E731  equilibrium on MPB

        eq = always_redraw(lambda: Dot(ax.c2p(qe(), 9 - 0.8 * qe()), radius=0.11, color=C_MPB
                                       ).set_stroke(WHITE, 2).set_z_index(9))
        drop = always_redraw(lambda: DashedLine(ax.c2p(qe(), 9 - 0.8 * qe()), ax.c2p(qe(), 0), color=C_MPB,
                                                stroke_width=2.5, dash_length=0.08).set_z_index(2))
        opt = Dot(ax.c2p(6.25, 6), radius=0.11, color=C_POS).set_stroke(WHITE, 2).set_z_index(9)
        opt_l = DashedLine(ax.c2p(6.25, 6), ax.c2p(6.25, 0), color=C_POS, stroke_width=2.5, dash_length=0.08)
        lm = MathTex("Q_m", font_size=34, color=C_MPB).next_to(ax.c2p(5, 0), DOWN, buff=0.1)
        ls = MathTex("Q^*", font_size=34, color=C_POS).next_to(ax.c2p(6.25, 0), DOWN, buff=0.1).align_to(lm, UP)

        def gap():
            q = qe()
            if q > 6.2:
                return VGroup()
            return Polygon(ax.c2p(q, 9 - 0.8 * q), ax.c2p(6.25, 6), ax.c2p(q, 11 - 0.8 * q), stroke_color=C_GAP,
                           stroke_width=2, fill_color=C_GAP, fill_opacity=0.5).set_z_index(5)
        gp = always_redraw(gap)
        ext = DoubleArrow(ax.c2p(1.6, 7.72), ax.c2p(1.6, 9.72), buff=0, color=C_POS, stroke_width=5, tip_length=0.14,
                          max_tip_length_to_length_ratio=0.4).set_z_index(8)
        ext_l = VGroup(DoubleArrow(DOWN * 0.25, UP * 0.25, buff=0, color=C_POS, stroke_width=5, tip_length=0.12,
                                   max_tip_length_to_length_ratio=0.4),
                       lat("external benefit", 22, color=C_POS, weight=BOLD),
                       am("· ለሌሎች", 22, color=C_POS, weight=BOLD)).arrange(RIGHT, buff=0.12)
        # left column: the story
        cx = -4.45
        title = VGroup(am("የክትባት ገበያ", 36, weight=BOLD), lat("market for vaccination", 22, color=DIM)
                       ).arrange(DOWN, buff=0.08).move_to(P(cx, 2.65))
        ext_l.move_to(P(cx, 1.75))
        qv = ValueTracker(5)
        q_ro = self.readout("Q", qv, decimals=2, color=C_MPB, size=34).move_to(P(cx, 1.0))
        under = tag("under-production · በቂ አይቀርብም", C_GAP, 22)
        under.move_to(P(cx, 0.25))
        closed = tag("Q = Q*  · ክፍተቱ ተዘጋ", C_POS, 22).move_to(under)
        gv = gov_building(0.62).move_to(P(cx - 1.1, -1.0))
        sub_t = VGroup(tag("subsidy · ድጎማ", C_GOV, 22, fg=WHITE), am("ነጻ ክትባት", 24, color=C_GOV, weight=BOLD)
                       ).arrange(DOWN, buff=0.12).next_to(gv, RIGHT, buff=0.3)
        sh_arr = Arrow(ax.c2p(3.2, 3.66), ax.c2p(3.2, 1.66), buff=0, color=C_GOV, stroke_width=6,
                       max_tip_length_to_length_ratio=0.3).set_z_index(8)

        self.play(FadeIn(title, shift=DOWN * 0.2), Create(ax), FadeIn(ylab), FadeIn(xlab), run_time=0.6)
        self.add(sline)
        self.play(Create(mpb), FadeIn(l_mpb), FadeIn(sline), FadeIn(l_s), run_time=0.7)
        self.add(drop, eq)
        self.play(FadeIn(eq, scale=0.5), FadeIn(drop), FadeIn(lm), FadeIn(q_ro), run_time=0.4)
        self.play(GrowFromCenter(ext), FadeIn(ext_l), run_time=0.45)
        self.play(TransformFromCopy(mpb, msb), FadeIn(l_msb), run_time=0.7)
        c.until(self.at(c, "በቂ") - 0.3)
        self.add(gp)
        self.sfx("wrong", -14)
        self.play(FadeIn(opt, scale=0.5), Create(opt_l), FadeIn(ls), FadeIn(gp), FadeIn(under, scale=1.2),
                  run_time=0.6)
        self.play(Indicate(under, color=C_GAP, scale_factor=1.05), run_time=0.4)
        c.until(self.at(c, "መንግሥት") - 0.2)
        self.sfx("whoosh", -12)
        self.play(FadeIn(gv, shift=DOWN * 0.3), FadeIn(sub_t), FadeIn(ghost), run_time=0.5)
        self.play(GrowArrow(sh_arr), run_time=0.35)
        self.play(s.animate.set_value(2), qv.animate.set_value(6.25), run_time=max(0.8, c.left(0.7)),
                  rate_func=rate_functions.ease_in_out_sine)
        self.sfx("ding", -12)
        self.play(ReplacementTransform(under, closed), Flash(opt, color=C_POS, line_length=0.2, num_lines=12),
                  run_time=max(1 / 30, c.left(0.8)))

    # ------------------------------------------------------------------ after the reveal
    WHY = [("A", "ሙዚቃው", "music", "ጎረቤት እንቅልፍ ያጣል"), ("B", "ጭሱ", "smoke", "second-hand smoke · ጤና"),
           ("D", "ልቅ", "cow", "tragedy of the commons")]

    def beat_why(self, c):
        tg = getattr(self, "answer_tag", None)
        if tg is not None:
            box = self.opts[self.answer_k][0]
            if not (tg.get_top()[1] <= box.get_top()[1] + 0.01):
                self.play(FadeOut(tg), run_time=0.2)
        sz = 22 if PORTRAIT else 24
        for k, mk, kind, why in self.WHY:
            c.until(self.at(c, mk) - 0.05)
            i = "ABCD".index(k)
            chip = self.row_chip(i, [icon(kind, 0.42), lat("−", sz + 8, color=C_NEG, weight=BOLD),
                                     txt(why, sz, C_NEG)], C_NEG, cover=0.6)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(0.6), FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
            self.play(Wiggle(chip[1][0]), run_time=0.4)
        self.wait_rest(c)

    def bins(self, size):
        def one(sign, word, am_word, color, kinds):
            h = VGroup(lat(sign, size + 10, color=color, weight=BOLD), lat(word, size, color=color, weight=BOLD)
                       ).arrange(RIGHT, buff=0.15)
            sub = am(am_word, size - 6, color=DIM, weight=BOLD)
            ics = VGroup(*[icon(k, 0.75) for k in kinds]).arrange(RIGHT, buff=0.35)
            inner = VGroup(h, sub, ics).arrange(DOWN, buff=0.18)
            box = RoundedRectangle(corner_radius=0.18, width=max(inner.width + 0.5, 3.4), height=inner.height + 0.45,
                                   stroke_color=color, stroke_width=3, fill_color=C_CARD, fill_opacity=1)
            return VGroup(box, inner.move_to(box))
        pos = one("+", "positive", "ሦስተኛው ወገን ይጠቀማል", C_POS, ["vax"])
        neg = one("−", "negative", "ሦስተኛው ወገን ይጎዳል", C_NEG, ["music", "smoke", "cow"])
        pos[0].stretch_to_fit_height(neg[0].height)
        pos[1].move_to(pos[0])
        return VGroup(pos, neg).arrange(RIGHT, buff=0.4, aligned_edge=UP)

    def beat_tip(self, c):
        line = VGroup(am("ሁልጊዜ ሦስተኛውን ወገን ተመልከቱ", 34, weight=BOLD), lat("third party", 28, color=C_THIRD, weight=BOLD)
                      ).arrange(RIGHT, buff=0.25)
        b = self.bins(30)
        g = self.card("የፈተና ምክር", [line, b])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ሁልጊዜ") - 0.1)
        self.play(FadeIn(line, shift=UP * 0.15), run_time=0.45)
        c.until(self.at(c, "ከተጠቀመ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(b[0], shift=UP * 0.2), run_time=0.45)
        c.until(self.at(c, "ከተጎዳ") - 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(b[1], shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(b[0][1][2], color=C_POS, scale_factor=1.1), run_time=max(1 / 30, c.left(0.6)))

    def beat_tt_tip(self, c):
        line = VGroup(am("ሦስተኛው ወገን", 32, color=C_THIRD, weight=BOLD), lat("third party", 24, color=C_THIRD,
                                                                           weight=BOLD)).arrange(RIGHT, buff=0.2)
        b = self.bins(28)
        g = self.card("አስታውሱ", [line, b])
        box, content = g
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        c.until(self.at(c, "ሦስተኛው") - 0.1)
        self.play(FadeIn(line, shift=UP * 0.15), run_time=0.4)
        c.until(self.at(c, "ከተጠቀመ") - 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(b[0], shift=UP * 0.2), FadeIn(b[1], shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(b[0], color=C_POS, scale_factor=1.04), run_time=max(1 / 30, c.left(0.6)))


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


VERDICT = {"A": False, "B": False, "C": True, "D": False}
RECAP = ["externality = በሦስተኛ ወገን ላይ", "ክትባት ጎረቤትንም ይጠብቃል (+)", "መልሱ C · positive externality"]


# =============================================================== YouTube 16:9
class YouTube(Q09):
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
            self.play(Circumscribe(self.q_hl, color=C_POS, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("optAB", subtitle=False) as c:
            self.beat_opts(c, "AB")
        with self.cue("optCD", subtitle=False) as c:
            self.beat_opts(c, "CD")
        with self.cue("pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("define") as c:
            self.clear(c.t(0.05))
            self.beat_define(c)
        with self.cue("sign") as c:
            self.beat_sign(c)
        with self.cue("vaccine") as c:
            self.clear(c.t(0.05))
            self.beat_vaccine(c)
        with self.cue("free") as c:
            self.beat_free(c)
        with self.cue("subsidy") as c:
            self.clear(c.t(0.05))
            self.beat_subsidy(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.set_onsets(c, ("ውጫዊ", "ክትባት", "መልሱ"))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 10, "Asymmetric information ምንድን ነው?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.set_onsets(c, ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም"))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q09):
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
            self.play(Circumscribe(self.q_hl, color=C_POS, buff=0.06), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.set_onsets(c, ("ሶስት", "ሁለት", "አንድ"))
            self.beat_countdown(c)
        with self.cue("tt_vaccine") as c:
            self.clear(c.t(0.04))
            self.beat_tt_vaccine(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "C", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.08))
            self.beat_tt_tip(c)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 10", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
