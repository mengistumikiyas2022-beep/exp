"""2017 E.C. History · Question 11 — how the Ottoman Turks diminished European dominance in the Mediterranean in the
15th and 16th centuries: they conquered vast territories of the region (A).

No key is published for this paper; answer determined independently (see question.md): from north-west Anatolia the
Ottomans spread into the Balkans, took Constantinople in 1453 (the end of the Byzantine Empire), then Syria and Egypt
(1516–17), Rhodes (1522) and the North African coast (Algiers, Tripoli, Tunis by 1574); their navy beat a European
Holy League fleet at Preveza (1538). The eastern and southern shores and the trade routes to Asia were in Ottoman
hands. C (the trap): they did not refuse trade — they controlled and taxed it and traded with Venice and France;
B: they were a Muslim state; D: language is not how military dominance was won.
What the animation shows:
    * HOOK: the sea with Europe's blue sea lanes ("European dominance"), then two neutral panels — crossed swords
      over a galley ("vast conquest?") and a closed gate with coins ("refusing trade?"), each with a "?".
    * TRAP: option C is boxed; a chip "a closed gate ✗ — trade did not stop", then "open gate + coin: controlled, taxed".
    * RISE: a Mediterranean map; Ottoman orange grows over Anatolia, then the Balkans (live year 1300 → 1450);
      Constantinople is still Byzantine violet.
    * 1453: swords at Constantinople; it turns orange → Istanbul; the Byzantine chip is crossed out; live counter of
      key places taken.
    * 16TH CENTURY: Syria, Egypt, Rhodes, then the North African coast (live year 1516 → 1574, counter to 7).
    * NAVY: blue Holy League galleys meet the orange fleet at Preveza (1538) and fall back; the eastern sea shades orange.
    * ROUTES: gold trade routes from Asia end in Ottoman ports; tax coins pop at each gate; a European ship turns
      west through Gibraltar: the search for a new sea route.
    * WHY: B crescent — a Muslim state · C open gate + coin — they traded · D speech bubble — language ≠ power.
Colours: Ottoman orange · European blue · Byzantine violet · trade routes / coins gold · option key words pink;
correct yellow, wrong red marks from the kit.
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
from thumbnails import (ALEPPO, ALEX, ALG, ALGIERS, ANATOLIA, BALKANS, BURSA, C_BYZ, C_EUR, C_GOLD, C_KEY,  # noqa: E402
                        C_OTT, C_ROUTE, CAIRO, CONST, CONST_AREA, DAMASCUS, EGYPT, GENOA, LANE_GEN, LANE_VEN_ALEX,
                        LANE_VEN_CONST, PREVEZA, RHODES, ROUTE_ALEPPO, ROUTE_RED, ROUTE_SILK, SYRIA, TRIPOLI, TRP,
                        TUN, TUNIS, VENICE, MedMap, bubble, coin, crescent, cross_icon, gate, ship, swords)

SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["1453 · ቁስጥንጥንያ ተያዘች",
         "ግብፅና ሰሜን አፍሪካም ተያዙ",
         "ሰፊ ወረራ (conquest) · መልሱ A"]

_vs.SUB_COLOURS += [(r"Ottoman Turkey|Constantinople", C_OTT), (r"European dominance", C_EUR)]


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


def label2(a, e, color, sa=28, se=19, buff=0.04):
    return VGroup(am(a, sa, color=color, weight=BOLD), lat(e, se, color=DIM)).arrange(DOWN, buff=buff)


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


def plate(w, h, color=DIM):
    return RoundedRectangle(corner_radius=0.22, width=w, height=h, stroke_color=color, stroke_width=3,
                            fill_color=C_PANEL, fill_opacity=1)


def pill(content, color, fill=BG):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + 0.36, height=content.height + 0.24,
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box))


def map_label(text, color, size=22):
    t = am(text, size, color=color, weight=BOLD)
    return t.set_stroke(BG, 5, background=True).set_z_index(7)


def pin(point, color, r=0.08):
    return VGroup(Dot(point, radius=r * 1.8, color=color, fill_opacity=0.3),
                  Dot(point, radius=r, color=color).set_stroke(BG, 2)).set_z_index(6)


class Q11(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q11"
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
                c.onsets = o[:3] if len(o) >= 3 else [c.dur * f for f in (0.02, 0.3, 0.65)]
            elif cid == "why":                    # one chip per spoken sentence (B, C, D); the 2nd gap-0.5 onset
                o = self._ons(cid, 0.5)           # is the tail of sentence 1 ("… ነበሩ"), so it is skipped
                c.onsets = [o[0], o[2], o[3]] if len(o) >= 4 else [c.dur * f for f in (0.01, 0.35, 0.62)]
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

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def step(self, c, rt):
        """a run_time that never runs past the voice."""
        return max(FPS, min(rt, c.left(0.6)))

    def header(self, parts, size=40, y=None):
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

    def live_year(self, tracker, size=26):
        """'ዓመት 1453' with a live integer (no thousands comma)."""
        lab = am("ዓመት", size, color=INK, weight=BOLD)
        num = DecimalNumber(tracker.get_value(), num_decimal_places=0, group_with_commas=False,
                            font_size=round(size * 1.8), color=INK)
        num.next_to(lab, RIGHT, buff=0.2)

        def upd(m):
            m.set_value(tracker.get_value())
            m.next_to(lab, RIGHT, buff=0.2)
            for s in m.get_family():
                s.set_z_index(20)
        num.add_updater(upd)
        return VGroup(lab, num).set_z_index(20)

    def chip(self, parts, color, size=24):
        g = pill(row_of(parts, size, buff=0.15), color)
        wmax = 4.3 if not PORTRAIT else 6.2
        if g.width > wmax:
            g.scale_to_fit_width(wmax)
        return g

    # ------------------------------------------------------------------ the map
    def build_map(self, w, center):
        m = MedMap(w)
        m.move_to(center)
        s = w / 8.6
        lanes = VGroup(*[DashedVMobject(m.line(p, C_EUR, 5), num_dashes=n) for p, n in
                         ((LANE_VEN_ALEX, 34), (LANE_VEN_CONST, 40), (LANE_GEN, 44))]).set_z_index(5)
        eur = VGroup(pin(m.ll(*VENICE), C_EUR, 0.07 * s), pin(m.ll(*GENOA), C_EUR, 0.07 * s))
        eur_l = VGroup(map_label("ቬኒስ", C_EUR, round(20 * s)).next_to(eur[0], UP, buff=0.04),
                       map_label("ጄኖዋ", C_EUR, round(20 * s)).next_to(eur[1], UL, buff=0.02))
        const = pin(m.ll(*CONST), C_BYZ, 0.09 * s).set_z_index(8)
        const_l = map_label("ቁስጥንጥንያ", C_BYZ, round(20 * s)).next_to(const, UR, buff=0.02)
        return dict(m=m, s=s, lanes=lanes, eur=eur, eur_l=eur_l, const=const, const_l=const_l)

    def grow_region(self, pts, origin, rt, extra=(), opacity=0.62):
        r = self.mp["m"].region(pts, C_OTT, opacity)
        self.play(GrowFromPoint(r, self.mp["m"].ll(*origin)), *extra, run_time=rt)
        return r

    # ------------------------------------------------------------------ hook: conquest, or refusing trade?
    def war_plate(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        k = h / 3.3
        sw = swords(2.0 * k).move_to(c0 + DOWN * 0.25 * k + LEFT * 0.75 * k)
        sh = ship(1.45 * k, C_OTT).move_to(c0 + DOWN * 0.55 * k + RIGHT * 1.0 * k)
        lab = label2("ሰፊ ወረራ?", "vast conquest?", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(sw, RIGHT, buff=0.05).shift(UP * 0.35)
        g = VGroup(pl, sw, sh, lab, qm)
        g.parts = dict(pl=pl, pic=VGroup(sw, sh), lab=lab, qm=qm)
        return g

    def gate_plate(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        k = h / 3.3
        gt = gate(1.75 * k).move_to(c0 + DOWN * 0.35 * k + LEFT * 0.5 * k)
        cs = VGroup(coin(1.0 * k), coin(0.82 * k)).arrange(DOWN, buff=0.05).next_to(gt, RIGHT, buff=0.35 * k)
        lab = label2("ንግድ በመከልከል?", "refusing trade?", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(cs, RIGHT, buff=0.1).shift(UP * 0.3)
        g = VGroup(pl, gt, cs, lab, qm)
        g.parts = dict(pl=pl, pic=VGroup(gt, cs), lab=lab, qm=qm)
        return g

    def beat_hook(self, c):
        icon = crescent(1.1)
        tt = am("የኦቶማን ቱርኮችና ሜዲትራኒያን", 50 if PORTRAIT else 58, color=C_OTT, weight=BOLD)
        title = VGroup(icon, tt).arrange(RIGHT, buff=0.3)
        fit(title, L["max_w"])
        if PORTRAIT:
            title.move_to(P(L["cx"], 4.75))
            mp = self.build_map(6.4, P(L["cx"], 1.7))
            A, B = self.war_plate(5.6, 2.75), self.gate_plate(5.6, 2.75)
            A.move_to(P(L["cx"], 2.35))
            B.move_to(P(L["cx"], -0.95))
            vs = am("ወይስ", 34, color=C_ACC, weight=BOLD).move_to(P(L["cx"], 0.7)).set_z_index(5)
            dom_pos = P(L["cx"], -0.15)
        else:
            title.move_to(P(0, 2.95))
            mp = self.build_map(8.0, P(0, -0.55))
            A, B = self.war_plate(5.3, 3.3), self.gate_plate(5.3, 3.3)
            A.move_to(P(-3.6, -0.35))
            B.move_to(P(3.6, -0.35))
            vs = am("ወይስ", 40, color=C_ACC, weight=BOLD).move_to(P(0, -0.35))
            dom_pos = P(0, mp["m"].get_top()[1] + 0.42)
        m = mp["m"]
        s = mp["s"]
        ships = VGroup(ship(0.42 * s, C_EUR).move_to(m.ll(17.2, 41.2)).set_z_index(8),
                       ship(0.42 * s, C_EUR).move_to(m.ll(12.0, 38.6)).set_z_index(8))
        dom = pill(row_of([("የአውሮፓ የበላይነት", C_EUR), lat("· European dominance", 20, color=DIM)], 26), C_EUR)
        dom.move_to(dom_pos).set_z_index(9)
        a, b = A.parts, B.parts
        self.sfx("whoosh", -8)
        self.play(GrowFromCenter(icon), FadeIn(tt, shift=UP * 0.2), run_time=min(0.8, max(0.4, c.t(0.08))))
        self.until_at(c, "በሜዲትራኒያን", 0.1)
        self.play(FadeIn(m), run_time=0.5)
        self.sfx("whoosh", -12)
        self.play(*[Create(l) for l in mp["lanes"]], FadeIn(mp["eur"], scale=0.5), FadeIn(mp["eur_l"]),
                  run_time=1.0, rate_func=linear)
        self.until_at(c, "የበላይነት", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(ships, shift=RIGHT * 0.2), FadeIn(dom, shift=DOWN * 0.15), run_time=0.45)
        t_ship = max(0.5, self.at(c, "በወረራ") - c.elapsed - 0.5)
        self.play(ships[0].animate.move_to(m.ll(19.8, 37.6)), ships[1].animate.move_to(m.ll(16.6, 36.9)),
                  run_time=t_ship, rate_func=smooth)
        map_grp = VGroup(m, mp["lanes"], mp["eur"], mp["eur_l"], ships, dom)
        self.drop(map_grp, rt=0.3)
        self.until_at(c, "በወረራ", 0.05)
        self.sfx("thud", -14)
        self.play(FadeIn(a["pl"]), FadeIn(a["lab"], shift=DOWN * 0.1), GrowFromCenter(a["pic"][0]),
                  FadeIn(a["pic"][1], shift=RIGHT * 0.3), run_time=0.45)
        self.play(FadeIn(a["qm"], scale=0.5), run_time=0.25)
        self.until_at(c, "ወይስ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(vs, scale=1.3), FadeIn(b["pl"]), FadeIn(b["lab"], shift=DOWN * 0.1), FadeIn(b["pic"]),
                  run_time=0.45)
        self.play(FadeIn(b["qm"], scale=0.5), run_time=0.25)
        self.play(Wiggle(a["qm"]), Wiggle(b["qm"]), run_time=self.step(c, 0.9))
        self.hook = VGroup(title, A, B, vs)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("Conquered",), "B": ("Christianity",), "C": ("Refused",), "D": ("language",)}

    def build_question(self, *a, **k):
        card = super().build_question(*a, **k)
        if not PORTRAIT and self.opts.get_bottom()[1] < L["sub_top"] + 0.35:
            card.scale(0.93, about_edge=UP)   # leave room for a two-line subtitle under row D
        return card

    def row_chip(self, i, content, color=C_BAD, size=None, cover=0.0):
        """9:16: when the option wraps and its last line is short, the chip sits beside that last line, off the
        option text; otherwise the kit's placement."""
        row = self.opts[i]
        lines = row[2]
        if PORTRAIT and len(lines) >= 2:
            last = lines[-1]
            left_lim = last.get_right()[0] + 0.25
            right_lim = row[0].get_right()[0] - 0.75
            if right_lim - left_lim >= 2.0:
                size = size or 22
                parts = [am(content, size, color=INK)] if isinstance(content, str) else list(content)
                g = VGroup(*parts).arrange(RIGHT, buff=0.2)
                box = RoundedRectangle(corner_radius=0.1, width=g.width + 0.3, height=g.height + 0.18,
                                       stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
                chip = VGroup(box, g.move_to(box))
                hmax = last.height + 0.2
                if chip.height > hmax:
                    chip.scale_to_fit_height(hmax)
                if chip.width > right_lim - left_lim:
                    chip.scale_to_fit_width(right_lim - left_lim)
                return chip.move_to([right_lim - chip.width / 2, last.get_y(), 0]).set_z_index(12)
        return super().row_chip(i, content, color, size, cover)

    def card_in(self):
        self.build_question(Q, highlight=("diminish", "dominance"))
        for g in self.q_hl:
            g.set_color(C_ACC)
        for line in self.q_stem:
            for w, col in (("Ottoman Turkey", C_OTT), ("European", C_EUR)):
                g = find_word(line, w)
                if g is not None:
                    g.set_color(col)

    def row_words(self, row, words):
        out = VGroup()
        for w in words:
            for line in row[2]:
                g = find_word(line, w)
                if g is not None:
                    out.add(g)
                    break
        return out

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.4))
        self.until_at(c, "የበላይነት", 0.1)
        if len(self.q_hl):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=self.step(c, 0.9))
        self.tail(c)

    def show_opts(self, c, pairs):
        for i, mk in pairs:
            self.until_at(c, mk, 0.05)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=min(0.35, c.left(0.3)))
            g = self.row_words(row, self.KEY["ABCD"[i]])
            if len(g):
                self.play(g.animate.set_color(C_KEY), run_time=min(0.3, c.left(0.3)))
        self.wait(max(FPS, c.left(0.2)))

    # ------------------------------------------------------------------ trap: option C
    def beat_trap(self, c):
        C = self.opts[2]
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        sz = 22 if PORTRAIT else 24
        cov = 0.6 if PORTRAIT else 0.0
        self.until_at(c, "ሲ ነው", 0.1)
        self.sfx("pop", -12)
        self.play(C[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        self.until_at(c, "ኦቶማኖች", 0.1)
        g1 = gate(0.36)
        g1.add(x_mark(r=0.11).move_to(g1.get_corner(UR) + LEFT * 0.02).set_z_index(13))
        chip1 = self.row_chip(2, [g1, am("ንግድን አላቆሙም", sz, color=INK, weight=BOLD)], color=C_ACC, cover=cov)
        self.sfx("pop", -12)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=0.4)
        self.until_at(c, "ንግዱን", 0.15)
        cn = coin(0.5)
        chip2 = self.row_chip(2, [gate(0.36, closed=False), cn,
                                  am("ተቆጣጠሩት · ቀረጥ ጣሉ", sz, color=C_ROUTE, weight=BOLD)], color=C_ACC, cover=cov)
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip1, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        self.remove(chip1)
        self.until_at(c, "ቀረጥም", 0.1)
        self.sfx("ding", -14)
        self.play(Wiggle(chip2[1][1]), Indicate(chip2[1][2], color=WHITE, scale_factor=1), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ rise: Anatolia → the Balkans (16:9)
    MAP_C = P(-2.1, -0.25)
    MAP_W = 9.0
    PX = 4.8            # right panel centre

    def chip_y(self, k):
        return 0.55 - 0.72 * k

    def beat_rise(self, c):
        head = self.header([crescent(0.75), ("የኦቶማን መስፋፋት", C_OTT),
                            lat("· Ottoman expansion", 30, color=DIM, weight=BOLD)])
        mp = self.build_map(self.MAP_W, self.MAP_C)
        self.mp = mp
        m = mp["m"]
        self.swap_header(head, rt=0.3)
        self.year = ValueTracker(1300)
        yr = self.live_year(self.year, 28).move_to(P(self.PX, 2.25))
        self.play(FadeIn(m), FadeIn(mp["lanes"]), FadeIn(mp["eur"]), FadeIn(mp["eur_l"]), FadeIn(mp["const"]),
                  FadeIn(mp["const_l"]), FadeIn(yr), run_time=0.45)
        self.until_at(c, "ከአናቶሊያ", 0.1)
        lab_a = map_label("አናቶሊያ", INK, 24).move_to(m.ll(32.8, 39.0))
        self.sfx("whoosh", -12)
        t1 = max(0.8, self.on(c, 1, 0.5, 0.1, gap=0.5) - c.elapsed - 0.35)
        r_an = self.mp["m"].region(ANATOLIA, C_OTT, 0.62)
        self.frozen(yr, GrowFromPoint(r_an, m.ll(*BURSA)), self.year.animate.set_value(1400), run_time=t1)
        self.play(FadeIn(lab_a, scale=0.8), run_time=0.3)
        c.until(self.on(c, 1, 0.5, 0.1, gap=0.5))          # "ወደ ባልካን ተስፋፉ"
        lab_b = map_label("ባልካን", INK, 24).move_to(m.ll(22.9, 43.0))
        arr = Arrow(m.ll(28.2, 40.0), m.ll(25.2, 41.9), buff=0, color=C_OTT, stroke_width=7,
                    max_tip_length_to_length_ratio=0.3).set_z_index(8)
        self.sfx("whoosh", -12)
        r_bal = self.mp["m"].region(BALKANS, C_OTT, 0.62)
        self.frozen(yr, GrowArrow(arr), GrowFromPoint(r_bal, m.ll(26.4, 40.6)), self.year.animate.set_value(1450),
                    run_time=self.step(c, 1.1))
        self.play(FadeIn(lab_b, scale=0.8), Indicate(mp["const"], color=C_BYZ, scale_factor=1.3),
                  run_time=self.step(c, 0.5))
        self.regions = VGroup(r_an, r_bal)
        self.map_labels = VGroup(lab_a, lab_b)
        self.rise_arrow = arr
        self.yr_ro = yr
        self.tail(c)

    # ------------------------------------------------------------------ 1453: Constantinople (16:9)
    def beat_const(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([lat("1453", 40, color=C_OTT, weight=BOLD), ("ቁስጥንጥንያ", C_OTT),
                            lat("· Constantinople", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=0.3)
        self.drop(self.rise_arrow, rt=0.2)
        sw = swords(0.55).move_to(m.ll(27.6, 42.6)).set_z_index(9)
        self.sfx("thud", -12)
        self.frozen(self.yr_ro, GrowFromCenter(sw), self.year.animate.set_value(1453),
                    Flash(mp["const"], color=C_OTT, line_length=0.15, flash_radius=0.28, num_lines=10),
                    run_time=self.step(c, 1.2))
        c.until(self.on(c, 1, 0.27, 0.1, gap=0.5))       # "ቁስጥንጥንያን ያዙ" (the number words skew at())
        # live counter of key places taken
        self.n_places = ValueTracker(0)
        ro = self.readout("", self.n_places, "", decimals=0, color=C_OTT, size=54)
        cnt = VGroup(pin(ORIGIN, C_OTT, 0.11), label2("ቁልፍ ቦታዎች", "key places taken", C_OTT, 26, 17), ro
                     ).arrange(RIGHT, buff=0.25).move_to(P(self.PX, 1.4))
        new_l = map_label("ኢስታንቡል", C_OTT, 22).move_to(mp["const_l"])
        area = m.region(CONST_AREA, C_OTT, 0.62)
        ch1 = self.chip([lat("1453", 24, color=INK, weight=BOLD), ("ቁስጥንጥንያ", C_BYZ), lat("→", 24, weight=BOLD),
                         ("ኢስታንቡል", C_OTT)], C_OTT).move_to(P(self.PX, self.chip_y(0)))
        self.sfx("ding", -12)
        self.play(mp["const"].animate.set_color(C_OTT), FadeIn(area), Transform(mp["const_l"], new_l),
                  FadeIn(cnt), FadeIn(ch1, shift=LEFT * 0.2), run_time=0.5)
        self.frozen(cnt, self.n_places.animate.set_value(1), Flash(mp["const"], color=C_OTT, line_length=0.18,
                                                                   flash_radius=0.32, num_lines=12), run_time=0.4)
        c.until(self.on(c, 2, 0.45, 0.1, gap=0.5))       # "የባይዛንታይን"
        xm = x_mark(r=0.14)
        ch2 = self.chip([("የባይዛንታይን መንግሥት", C_BYZ), ("አበቃ", INK), xm], C_BYZ).move_to(P(self.PX, self.chip_y(1)))
        self.sfx("pop", -12)
        self.play(FadeIn(ch2, shift=LEFT * 0.2), mp["lanes"][1].animate.set_stroke(opacity=0.35), run_time=0.45)
        c.until(self.on(c, 3, 0.62, 0.0, gap=0.5) + 0.8)  # "… መንግሥትም አበቃ"
        self.sfx("thud", -14)
        self.play(Wiggle(xm), FadeOut(sw, scale=0.5), run_time=self.step(c, 0.8))
        self.remove(sw)
        self.regions.add(area)
        self.cnt = cnt
        self.chips = VGroup(ch1, ch2)
        self.tail(c)

    # ------------------------------------------------------------------ the 16th century (16:9)
    def place(self, point, name, direction, size=20):
        p = pin(self.mp["m"].ll(*point), C_OTT, 0.07)
        lab = map_label(name, C_OTT, size).next_to(p, direction, buff=0.04)
        return VGroup(p, lab)

    def beat_expand(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([("16ኛው ክፍለ ዘመን", C_OTT), lat("· the 16th century", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=0.3)
        self.drop(self.chips, rt=0.3)
        self.frozen(self.yr_ro, self.year.animate.set_value(1500), run_time=self.step(c, 0.8))
        sz = 22
        # Syria (1516)
        c.until(self.on(c, 2, 0.32, 0.15))               # "ሶሪያን"
        syr = self.place(DAMASCUS, "ሶሪያ", LEFT, sz)
        ch1 = self.chip([lat("1516", 24, color=INK, weight=BOLD), ("ሶሪያ", C_OTT)], C_OTT, 24)
        ch1.move_to(P(self.PX, self.chip_y(0)))
        self.sfx("whoosh", -12)
        r1 = m.region(SYRIA, C_OTT, 0.62)
        self.frozen(self.yr_ro, GrowFromPoint(r1, m.ll(36.5, 37.2)), self.year.animate.set_value(1516),
                    FadeIn(syr), FadeIn(ch1, shift=LEFT * 0.2), run_time=0.6)
        self.frozen(self.cnt, self.n_places.animate.set_value(2), run_time=0.2)
        # Egypt (1517)
        c.until(self.on(c, 3, 0.46, 0.15))       # "ግብፅንና …"
        egy = self.place(CAIRO, "ግብፅ", LEFT, sz)
        ch2 = self.chip([lat("1517", 24, color=INK, weight=BOLD), ("ግብፅ", C_OTT)], C_OTT, 24)
        ch2.move_to(P(self.PX, self.chip_y(1)))
        self.sfx("whoosh", -12)
        r2 = m.region(EGYPT, C_OTT, 0.62)
        self.frozen(self.yr_ro, GrowFromPoint(r2, m.ll(34.2, 31.0)), self.year.animate.set_value(1517),
                    FadeIn(egy), FadeIn(ch2, shift=LEFT * 0.2), run_time=0.55)
        self.frozen(self.cnt, self.n_places.animate.set_value(3), run_time=0.2)
        # Rhodes (1522)
        rh = m.islands["rhodes"]
        rh_l = map_label("ሮድስ", C_OTT, 18).next_to(rh, DOWN, buff=0.03)
        ch3 = self.chip([lat("1522", 24, color=INK, weight=BOLD), ("ሮድስ", C_OTT)], C_OTT, 24)
        ch3.move_to(P(self.PX, self.chip_y(2)))
        self.sfx("pop", -12)
        self.frozen(self.yr_ro, rh.animate.set_fill(C_OTT, opacity=1), FadeIn(rh_l), FadeIn(ch3, shift=LEFT * 0.2),
                    self.year.animate.set_value(1522), run_time=0.4)
        self.frozen(self.cnt, self.n_places.animate.set_value(4), run_time=0.2)
        # the North African coast (Algiers, Tripoli 1551, Tunis 1574), east → west as the year runs
        ch4 = self.chip([("ሰሜን አፍሪካ ጠረፍ", C_OTT), lat("· 1574", 24, color=INK, weight=BOLD)], C_OTT, 24)
        ch4.move_to(P(self.PX, self.chip_y(3)))
        span = max(1.2, self.at(c, "ያዙ") - c.elapsed - 0.35)
        afr = [(ALGIERS, ALG, "አልጀርስ", UP, 1529), (TRIPOLI, TRP, "ትሪፖሊ", DOWN, 1551), (TUNIS, TUN, "ቱኒስ", UP, 1574)]
        regs, labs = VGroup(), VGroup()
        self.play(FadeIn(ch4, shift=LEFT * 0.2), run_time=0.3)
        for k, (pts, pt, name, d, y) in enumerate(afr):
            r = m.region(pts, C_OTT, 0.62)
            lb = self.place(pt, name, d, sz - 2)
            regs.add(r)
            labs.add(lb)
            self.sfx("pop", -14)
            self.frozen(self.yr_ro, FadeIn(r), FadeIn(lb, scale=0.8), self.year.animate.set_value(y),
                        run_time=max(0.3, span / 3 - 0.2))
            self.frozen(self.cnt, self.n_places.animate.set_value(5 + k), run_time=0.15)
        self.regions.add(r1, r2, *regs)
        allr = VGroup(*self.regions)
        self.play(Indicate(allr, color=C_OTT, scale_factor=1), run_time=self.step(c, 0.7))
        self.chips = VGroup(ch1, ch2, ch3, ch4)
        self.places = VGroup(syr, egy, rh_l, labs)
        self.tail(c)

    # ------------------------------------------------------------------ the navy: Preveza 1538 (16:9)
    def beat_navy(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([ship(0.55, C_OTT), ("የባሕር ኃይሉ", C_OTT), lat("· the navy", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=0.3)
        self.drop(self.chips, self.yr_ro, rt=0.3)
        s = 0.42
        ott = VGroup(*[ship(s, C_OTT, facing=-1).move_to(m.ll(*p)).set_z_index(9)
                       for p in ((24.2, 34.6), (25.8, 34.0), (27.4, 34.7))])
        eur = VGroup(*[ship(s, C_EUR).move_to(m.ll(*p)).set_z_index(9) for p in ((12.6, 39.3), (11.8, 37.9),
                                                                             (13.6, 38.6))])
        pv = pin(m.ll(*PREVEZA), C_ACC, 0.07).set_z_index(8)
        pv_l = map_label("ፕሬቬዛ · 1538", C_ACC, 20).next_to(pv, UP, buff=0.05).shift(LEFT * 0.35)
        lab_o = map_label("የኦቶማን የባሕር ኃይል", C_OTT, 18).next_to(ott, DOWN, buff=0.05)
        lab_e = map_label("የአውሮፓውያን ኅብረት", C_EUR, 18).next_to(eur, DOWN, buff=0.05)
        self.sfx("whoosh", -12)
        self.play(FadeIn(ott, shift=LEFT * 0.3), FadeIn(lab_o), run_time=0.45)
        self.play(FadeIn(pv, scale=0.5), FadeIn(pv_l), run_time=0.3)
        self.play(FadeIn(eur, shift=RIGHT * 0.3), FadeIn(lab_e), run_time=0.4)
        t_sail = max(0.8, self.on(c, 1, 0.4, 0.15, gap=0.5) - c.elapsed)
        tgt_o = [(21.2, 38.2), (21.4, 37.2), (22.4, 37.8)]
        tgt_e = [(18.9, 39.2), (18.2, 38.2), (19.6, 38.0)]
        self.play(*[sh.animate.move_to(m.ll(*p)) for sh, p in zip(ott, tgt_o)],
                  *[sh.animate.move_to(m.ll(*p)) for sh, p in zip(eur, tgt_e)],
                  FadeOut(lab_o), FadeOut(lab_e), run_time=t_sail, rate_func=smooth)
        # the battle: the Holy League falls back
        self.until_at(c, "የአውሮፓውያንን", 0.1)
        clash = swords(0.6).move_to(m.ll(20.2, 37.0)).set_z_index(10)
        win = self.chip([lat("1538", 24, color=INK, weight=BOLD), ("ፕሬቬዛ", C_ACC), ("· የኦቶማን ድል", C_OTT)], C_OTT)
        win.move_to(P(self.PX, self.chip_y(0)))
        self.sfx("thud", -10)
        self.play(GrowFromCenter(clash), Flash(clash, color=C_OTT, line_length=0.2, flash_radius=0.45, num_lines=12),
                  run_time=0.5)
        self.sfx("whoosh", -12)
        self.play(*[sh.animate.shift(LEFT * 1.3).set_opacity(0.25) for sh in eur], FadeIn(win, shift=LEFT * 0.2),
                  run_time=self.step(c, 1.2))
        # the eastern sea is Ottoman
        self.until_at(c, "ምሥራቅ", 0.1)
        east = m.sea_part(19.0, 37.5, C_OTT, 0.5)
        el = map_label("ምሥራቅ ሜዲትራኒያን", C_OTT, 22).move_to(m.ll(25.0, 33.2)).set_z_index(8)
        ch2 = self.chip([("ምሥራቅ ሜዲትራኒያን", C_OTT), lat("→", 24, weight=BOLD), crescent(0.5)], C_OTT)
        ch2.move_to(P(self.PX, self.chip_y(1)))
        self.sfx("ding", -12)
        self.play(FadeIn(east), FadeIn(el), FadeOut(clash), FadeIn(ch2, shift=LEFT * 0.2),
                  mp["lanes"].animate.set_stroke(opacity=0.3), run_time=0.7)
        self.remove(clash)
        self.play(*[Indicate(sh, color=WHITE, scale_factor=1.15) for sh in ott], run_time=self.step(c, 0.8))
        self.chips = VGroup(win, ch2)
        self.navy_extra = VGroup(ott, eur, pv, pv_l, el)
        self.east = east
        self.tail(c)

    # ------------------------------------------------------------------ the trade routes to Asia (16:9)
    def beat_routes(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([coin(0.65), ("ወደ እስያ የሚወስዱ የንግድ መስመሮች", C_ROUTE)])
        self.swap_header(head, rt=0.3)
        self.drop(self.chips, self.navy_extra[0], self.navy_extra[1], rt=0.3)
        asia = pill(row_of([("እስያ", C_ROUTE), lat("→", 26, weight=BOLD)], 26), C_ROUTE)
        asia.next_to(m.land, UP, buff=0.1).align_to(m.land, RIGHT).set_z_index(9)
        routes = [ROUTE_SILK, ROUTE_ALEPPO, ROUTE_RED]
        paths = [m.line(r, C_ROUTE, 7) for r in routes]
        dashes = VGroup(*[DashedVMobject(p.copy(), num_dashes=n) for p, n in zip(paths, (22, 8, 12))]).set_z_index(7)
        self.until_at(c, "ወደ እስያ", 0.1)
        self.sfx("whoosh", -12)
        t_draw = max(0.8, self.on(c, 1, 0.35, 0.1, gap=0.5) - c.elapsed - 1.0)
        self.play(FadeIn(asia, shift=LEFT * 0.2), *[Create(d) for d in dashes], run_time=t_draw, rate_func=linear)
        toks = VGroup(*[coin(0.32).move_to(p.get_start()).set_z_index(9) for p in paths])
        self.add(toks)
        self.play(*[MoveAlongPath(t, p) for t, p in zip(toks, paths)], run_time=0.9,
                  rate_func=rate_functions.ease_in_out_sine)
        self.remove(toks)
        # every route ends in an Ottoman port: a toll at each gate
        c.until(self.on(c, 1, 0.35, 0.1, gap=0.5))      # "በኦቶマン እጅ ገቡ"
        ports = [CONST, (35.9, 35.55), ALEX]
        tolls = VGroup(*[VGroup(Circle(radius=0.2, color=C_OTT, stroke_width=4, fill_color=BG, fill_opacity=0.9),
                                coin(0.5)).move_to(m.ll(*p)).set_z_index(10) for p in ports])
        ch1 = self.chip([("የንግድ መስመሮቹ", C_ROUTE), lat("→", 24, weight=BOLD), ("በኦቶማን እጅ", C_OTT)], C_OTT)
        ch1.move_to(P(self.PX, self.chip_y(0)))
        ch2 = self.chip([coin(0.5), ("ቀረጥ ለኦቶማን", C_GOLD)], C_GOLD).move_to(P(self.PX, self.chip_y(1)))
        self.sfx("ding", -12)
        self.play(LaggedStart(*[GrowFromCenter(t) for t in tolls], lag_ratio=0.25), FadeIn(ch1, shift=LEFT * 0.2),
                  dashes.animate.set_stroke(width=9), run_time=0.8)
        self.play(FadeIn(ch2, shift=LEFT * 0.2), *[Indicate(t, color=C_GOLD, scale_factor=1.2) for t in tolls],
                  run_time=0.5)
        # Europe turns west: a new sea route
        self.until_at(c, "አውሮፓውያንም", 0.1)
        eship = ship(0.42, C_EUR, facing=-1).move_to(m.ll(5.0, 38.4)).set_z_index(10)
        path = m.line([(5.0, 38.4), (0.5, 37.6), (-3.0, 36.4), (-5.45, 35.95), (-7.6, 35.9), (-8.6, 33.6),
                       (-8.9, 31.0)], C_EUR, 6).set_z_index(8)
        trail = DashedVMobject(path.copy(), num_dashes=22).set_z_index(8)
        ch3 = self.chip([ship(0.42, C_EUR), ("አዲስ የባሕር መንገድ", C_EUR), lat("?", 26, color=C_EUR, weight=BOLD)], C_EUR)
        ch3.move_to(P(self.PX, self.chip_y(2)))
        self.sfx("whoosh", -10)
        self.play(FadeIn(eship, scale=0.6), run_time=0.3)
        t_s = max(1.0, self.on(c, 4, 0.82, 0.1, gap=0.5) - c.elapsed)
        self.play(MoveAlongPath(eship, path), Create(trail), run_time=t_s, rate_func=smooth)
        arr = Arrow(m.ll(-8.9, 31.6), m.ll(-8.9, 29.6) + DOWN * 0.35, buff=0, color=C_EUR, stroke_width=7,
                    max_tip_length_to_length_ratio=0.35).set_z_index(10)
        self.sfx("pop", -12)
        self.play(GrowArrow(arr), FadeIn(ch3, shift=LEFT * 0.2), run_time=0.45)
        self.play(Circumscribe(ch3, color=C_EUR, buff=0.06), run_time=self.step(c, 0.8))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_why(self, c, cover=0.0):
        sz = 22 if PORTRAIT else 24
        reasons = {
            "B": [crescent(0.5), am("ሙስሊም መንግሥት ነበሩ", sz, color=INK, weight=BOLD)],
            "C": [gate(0.34, closed=False), coin(0.42), am("ከአውሮፓ ጋር ይነግዱ ነበር", sz, color=INK, weight=BOLD)],
            "D": [bubble(0.4), am("ቋንቋ ≠ የጦር ኃይል", sz, color=INK, weight=BOLD)],
        }
        self.beat_why_wrong(c, reasons, cover=cover)
        self.tail(c)

    def beat_tip(self, c):
        sz = 38
        r1 = row_of([lat("'dominance'", sz, color=C_ACC, weight=BOLD), lat("=", sz, weight=BOLD),
                     ("የበላይነት", INK)], sz, buff=0.25)
        r2 = row_of([lat("→", sz, weight=BOLD), swords(0.6), ("ግዛት", C_OTT), lat("+", sz, weight=BOLD),
                     ship(0.55, C_OTT), ("የጦር ኃይል", C_OTT), lat("(conquest)", 24, color=DIM)], sz, buff=0.2)
        g = self.card("የፈተና ምክር", [r1, r2])
        box, content = g
        for mob in content[1:]:
            mob.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        for k, t in enumerate((self.on(c, 1, 0.33, 0.15, gap=0.5), self.on(c, 2, 0.58, 0.15, gap=0.5)), 1):
            c.until(t)
            self.sfx("pop", -12)
            self.play(content[k].animate.set_opacity(1), run_time=0.45)
        self.play(Circumscribe(content[2], color=C_OTT, buff=0.08), run_time=self.step(c, 0.9))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok: the conquests (portrait)
    def beat_tt_map(self, c):
        head = self.header([crescent(0.7), ("የኦቶማን መስፋፋት", C_OTT)], size=42)
        mp = self.build_map(6.4, P(L["cx"], 2.35))
        self.mp = mp
        m = mp["m"]
        base = m.region(ANATOLIA, C_OTT, 0.62)
        al = map_label("አናቶሊያ", INK, 18).move_to(m.ll(32.8, 39.0))
        n = ValueTracker(0)
        ro = self.readout("", n, "", decimals=0, color=C_OTT, size=52)
        cnt = VGroup(pin(ORIGIN, C_OTT, 0.11), am("የተያዙ ግዛቶች", 28, color=C_OTT, weight=BOLD), ro
                     ).arrange(RIGHT, buff=0.25).move_to(P(L["cx"], 0.5))
        self.frozen(cnt, FadeIn(head, shift=DOWN * 0.2), FadeIn(m), FadeIn(mp["lanes"]), FadeIn(mp["const"]),
                    FadeIn(base), FadeIn(al), FadeIn(cnt), run_time=0.45)
        self.hdr = head
        cw = 3.05
        spots = [P(L["cx"] - 1.6, -0.35), P(L["cx"] + 1.6, -0.35), P(L["cx"] - 1.6, -1.15), P(L["cx"] + 1.6, -1.15)]
        # "ቁስጥንጥንያን፣ ባልካንን፣ ግብፅንና ሰሜን አፍሪካን ያዙ።" — the first three on the comma onsets, North Africa inside
        # the third phrase (just before the next detected onset)
        when = [self.on(c, 0, 0.03, 0.05), self.on(c, 1, 0.16, 0.1), self.on(c, 2, 0.3, 0.1),
                self.on(c, 3, 0.47, 0.4)]
        steps = [
            ([lat("1453", 24, color=INK, weight=BOLD), ("ቁስጥንጥንያ", C_OTT)], [CONST_AREA], (29.0, 41.0)),
            ([("ባልካን", C_OTT)], [BALKANS], (26.4, 40.6)),
            ([lat("1517", 24, color=INK, weight=BOLD), ("ግብፅ", C_OTT)], [SYRIA, EGYPT], (35.0, 35.0)),
            ([("ሰሜን አፍሪካ", C_OTT)], [TRIPOLI, TUNIS, ALGIERS], (20.0, 31.5)),
        ]
        chips = VGroup()
        regs = VGroup(base)
        for k, (parts, polys, origin) in enumerate(steps):
            c.until(when[k])
            ch = self.chip(parts, C_OTT, 24)
            if ch.width > cw:
                ch.scale_to_fit_width(cw)
            ch.move_to(spots[k])
            rs = [m.region(p, C_OTT, 0.62) for p in polys]
            extra = [mp["const"].animate.set_color(C_OTT)] if k == 0 else []
            self.sfx("whoosh" if k else "thud", -12)
            self.frozen(cnt, *[GrowFromPoint(r, m.ll(*origin)) for r in rs], FadeIn(ch, shift=UP * 0.15),
                        n.animate.set_value(k + 1), *extra, run_time=0.55)
            regs.add(*rs)
            chips.add(ch)
        c.until(self.on(c, 2, 0.7, 0.1, gap=0.5))        # "ሰፊ ወረራ ነው!"
        east = m.sea_part(19.0, 37.5, C_OTT, 0.5)
        big = pill(row_of([swords(0.5), ("ሰፊ ወረራ!", C_OTT)], 34, buff=0.2), C_OTT).move_to(P(L["cx"], -1.98))
        self.sfx("ding", -10)
        self.play(FadeIn(east), FadeIn(big, scale=1.2), mp["lanes"].animate.set_stroke(opacity=0.25), run_time=0.5)
        self.play(Indicate(regs, color=C_OTT, scale_factor=1), Flash(big, color=C_OTT, line_length=0.2,
                                                                     flash_radius=1.4, num_lines=14),
                  run_time=self.step(c, 0.8))
        self.tail(c)


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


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
        self.card_in()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.show_opts(c, ((0, "ኤ፣"), (1, "ቢ፣")))
        with self.cue("opts2", subtitle=False) as c:
            self.show_opts(c, ((2, "ሲ፣"), (3, "ዲ፣")))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("rise") as c:
            self.clear(c.t(0.04))
            self.beat_rise(c)
        with self.cue("const") as c:
            self.beat_const(c)
        with self.cue("expand") as c:
            self.beat_expand(c)
        with self.cue("navy") as c:
            self.beat_navy(c)
        with self.cue("routes") as c:
            self.beat_routes(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c, cover=0.0)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 12, "የህዳሴ (Renaissance) ሊቃውንትና ሥራዎቻቸው")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q11):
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
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=self.step(c, 0.8))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_map") as c:
            self.clear(c.t(0.04))
            self.beat_tt_map(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c, cover=0.6)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            _cta(self, c, 12)
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
