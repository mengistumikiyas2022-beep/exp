"""2017 E.C. History · Question 10 — the nature of the relations between the Muslim sultanates and the other states
of medieval southern Ethiopia: competition and conflict (A).

No key is published for this paper; answer determined independently (see question.md): the sultanates (Shewa, Ifat,
Dawaro, Bali, Hadiya, Adal …) grew up along the Zeila trade route, and the prize — control of that route, its trade
and its tribute — made them rivals of each other and of the Christian kingdom (Ifat absorbs Shewa c. 1285; wars
under Amde Tsiyon 1332, Dawit, Zara Yaqob 1445; the climax under Imam Ahmad 1529–1543). B (commercial) names the
cause, not the nature of the relations; C contradicts their wealth and weight; D — they fought each other too.
What the animation shows:
    * HOOK: "Muslim sultanates" over two neutral panels — a caravan camel with gold and ivory ("only trade?") and
      crossed swords between a crescent and a cross ("competition and conflict?"). Both carry a "?"; neither is marked.
    * TRAP: option B is boxed; its chip agrees the sultanates were rich from trade, then turns into
      "trade → swords: the trade was the cause of the rivalry".
    * MAP: the Horn with the Gulf of Aden; six sultanate crescents pop up as they are named (live counter).
    * ROUTE: Zeila port, the dashed caravan route inland through the sultanates; gold and ivory tokens travel it
      (live caravan counter) — the trade route.
    * AMONG: swords between neighbours; Ifat's blue spreads over Shewa (1285); a live year readout and a rivalry meter.
    * CHRISTIAN: the Christian kingdom (violet) appears; both reach for the route; swords pop where they meet as the
      year runs 1332 → 1413 → 1445 (ruler chips); the meter climbs.
    * CLIMAX: 1529–1543 — a big orange arrow from Adal into the highlands (Imam Ahmad); the meter hits the top.
    * WHY: B trade = the cause, not the nature · C rich and strong · D they fought each other too.
Colours: sultanates teal · Ifat blue · trade route / goods gold · Christian kingdom violet · conflict orange ·
option key words peach; correct yellow, wrong red marks from the kit.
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
from thumbnails import (C_CHR, C_GOLD, C_IFAT, C_KEY, C_ROUTE, C_SULT, C_WAR, CHRISTIAN, ROUTE_MAIN,  # noqa: E402
                        ROUTE_SOUTH, SULT, SULT_NAMES, ZEILA, HornMap, camel, coin, cross_icon, crescent, swords,
                        tusk)

SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["የንግድ መስመሩ = ሽልማቱ (trade route)",
         "→ ፉክክር (competition)",
         "→ ግጭት (conflict) · መልሱ A"]
RECAP_MARKS = ("የንግድ", "ይህ", "ፉክክሩ")
WHY_MARKS = ("ንግዱ", "ሱልጣኔቶቹ", "እርስ")

_vs.SUB_COLOURS += [(r"Zeila", C_ROUTE), (r"\btrade\b", C_ROUTE)]

# label side for each sultanate on the map
LAB_DIR = {"shewa": DL, "ifat": UR, "dawaro": RIGHT, "bali": RIGHT, "hadiya": DOWN, "adal": DR}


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
    return t.set_stroke(BG, 5, background=True)


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q10"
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
            elif cid == "why":                    # one chip per spoken phrase (B, C, D)
                c.onsets = [self.at(c, m, 0.0) for m in WHY_MARKS]
            elif cid == "outro":
                c.onsets = [self.at(c, m, 0.0) for m in ("በኮሜንት", "ሰብስክራይብ", "ለጓደኞቻችሁም")]
            yield c

    def at(self, c, marker, early=0.08):
        tts = self.script["cues"][c.id]["tts"]
        i = tts.find(marker)
        if i < 0:
            print(f"[q10] WARNING: marker {marker!r} not in cue {c.id}", flush=True)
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
        """'ዓመት 1285' with a live integer (no thousands comma)."""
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
        g = VGroup(lab, num).set_z_index(20)
        return g

    def rivalry_meter(self, w=4.4):
        """a bar that fills as the rivalry grows (self.heat 0 → 1)."""
        self.heat = ValueTracker(0.0)
        frame = RoundedRectangle(corner_radius=0.12, width=w, height=0.44, stroke_color=C_WAR, stroke_width=3,
                                 fill_color=C_PANEL, fill_opacity=1)
        heat = self.heat

        def bar():
            v = max(0.002, heat.get_value())
            r = Rectangle(width=(w - 0.14) * v, height=0.3, stroke_width=0, fill_color=C_WAR, fill_opacity=1)
            r.move_to(frame.get_left() + RIGHT * (0.07 + r.width / 2)).set_y(frame.get_y())
            return r.set_z_index(3)
        fill = always_redraw(bar)
        lab = VGroup(swords(0.32), am("ፉክክርና ግጭት", 26, color=C_WAR, weight=BOLD)).arrange(RIGHT, buff=0.15)
        lab.next_to(frame, UP, buff=0.12).align_to(frame, LEFT)
        return VGroup(lab, frame), fill

    # ------------------------------------------------------------------ the map
    def build_map(self, w, center, labels=True, lsize=22):
        m = HornMap(w)
        m.move_to(center)
        kingdom = m.region(CHRISTIAN, C_CHR, 0.28, 3)
        dots = {k: crescent(0.55 * w / 6.2).move_to(m.ll(*p)).set_z_index(6) for k, p in SULT.items()}
        labs = {}
        if labels:
            for k, d in dots.items():
                labs[k] = map_label(SULT_NAMES[k][0], C_SULT, lsize).next_to(d, LAB_DIR[k], buff=0.06).set_z_index(7)
        path_main = m.line(ROUTE_MAIN, C_ROUTE, 6)
        path_south = m.line(ROUTE_SOUTH, C_ROUTE, 6)
        route = VGroup(DashedVMobject(path_main.copy(), num_dashes=46),
                       DashedVMobject(path_south.copy(), num_dashes=22)).set_z_index(4)
        port = VGroup(Circle(radius=0.15 * w / 6.2, fill_color=WHITE, fill_opacity=1, stroke_color=C_ROUTE,
                             stroke_width=4),
                      Dot(radius=0.05 * w / 6.2, color=C_ROUTE)).move_to(m.ll(*ZEILA)).set_z_index(6)
        return dict(m=m, kingdom=kingdom, dots=dots, labs=labs, path_main=path_main, path_south=path_south,
                    route=route, port=port)

    # ------------------------------------------------------------------ hook: only trade, or rivalry?
    def caravan_scene(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        rd = DashedLine(c0 + LEFT * (w / 2 - 0.35) + DOWN * (h / 2 - 0.55), c0 + RIGHT * (w / 2 - 0.35)
                        + DOWN * (h / 2 - 0.55), color=C_ROUTE, stroke_width=5, dash_length=0.12)
        cm = camel(1.25).move_to(c0 + LEFT * 0.7 + DOWN * 0.15)
        goods = VGroup(coin(0.75), coin(0.62), tusk(0.7)).arrange(RIGHT, buff=0.08).next_to(cm, RIGHT, buff=0.3)
        goods.shift(UP * 0.2)
        lab = label2("ንግድ ብቻ?", "only trade?", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(goods, UP, buff=0.05).shift(RIGHT * 0.3)
        g = VGroup(pl, rd, cm, goods, lab, qm)
        g.parts = dict(pl=pl, rd=rd, cm=cm, goods=goods, lab=lab, qm=qm)
        return g

    def swords_scene(self, w, h):
        pl = plate(w, h)
        c0 = pl.get_center()
        sw = swords(1.6).move_to(c0 + DOWN * 0.3)
        cr = crescent(1.0).move_to(c0 + LEFT * (w / 2 - 1.0) + DOWN * 0.35)
        cx = cross_icon(0.95).move_to(c0 + RIGHT * (w / 2 - 1.0) + DOWN * 0.35)
        lab = label2("ፉክክርና ግጭት?", "competition and conflict?", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(sw, RIGHT, buff=0.1).shift(UP * 0.3)
        g = VGroup(pl, sw, cr, cx, lab, qm)
        g.parts = dict(pl=pl, sw=sw, cr=cr, cx=cx, lab=lab, qm=qm)
        return g

    def beat_hook(self, c):
        icon = crescent(1.2)
        tt = am("የሙስሊም ሱልጣኔቶች ግንኙነት", 52 if PORTRAIT else 58, color=C_SULT, weight=BOLD)
        title = VGroup(icon, tt).arrange(RIGHT, buff=0.3)
        fit(title, L["max_w"])
        if PORTRAIT:
            title.move_to(P(L["cx"], 4.75))
            A, B = self.caravan_scene(5.6, 2.75), self.swords_scene(5.6, 2.75)
            A.move_to(P(L["cx"], 2.35))
            B.move_to(P(L["cx"], -0.95))
            vs = am("ወይስ", 34, color=C_ACC, weight=BOLD).move_to(P(L["cx"], 0.7)).set_z_index(5)
        else:
            title.move_to(P(0, 2.95))
            A, B = self.caravan_scene(5.3, 3.3), self.swords_scene(5.3, 3.3)
            A.move_to(P(-3.6, -0.35))
            B.move_to(P(3.6, -0.35))
            vs = am("ወይስ", 40, color=C_ACC, weight=BOLD).move_to(P(0, -0.35))
        a, b = A.parts, B.parts
        self.sfx("whoosh", -8)
        self.play(GrowFromCenter(icon), FadeIn(tt, shift=UP * 0.2), run_time=min(0.8, max(0.4, c.t(0.08))))
        self.until_at(c, "ንግድ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(a["pl"]), FadeIn(a["lab"], shift=DOWN * 0.1), Create(a["rd"]), FadeIn(a["cm"], shift=RIGHT * 0.3),
                  run_time=0.45)
        self.play(LaggedStart(*[FadeIn(g, scale=0.5) for g in a["goods"]], lag_ratio=0.3), FadeIn(a["qm"], scale=0.5),
                  run_time=0.5)
        self.until_at(c, "ወይስ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(vs, scale=1.3), FadeIn(b["pl"]), FadeIn(b["lab"], shift=DOWN * 0.1), FadeIn(b["cr"]),
                  FadeIn(b["cx"]), run_time=0.45)
        self.until_at(c, "ፉክክርና", 0.1)
        self.sfx("thud", -14)
        self.play(GrowFromCenter(b["sw"]), FadeIn(b["qm"], scale=0.5), run_time=0.45)
        self.play(Wiggle(a["qm"]), Wiggle(b["qm"]), run_time=max(0.3, min(0.9, c.left(0.7))))
        self.hook = VGroup(title, A, B, vs)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("competition",), "B": ("commercial",), "C": ("weak",), "D": ("alliance",)}

    def card_in(self):
        self.build_question(Q, highlight=("nature", "relation"))
        for g in self.q_hl:
            g.set_color(C_ACC)
        for line in self.q_stem:
            for w in ("Muslim", "Sultanates"):
                g = find_word(line, w)
                if g is not None:
                    g.set_color(C_SULT)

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
        self.until_at(c, "ግንኙነት", 0.1)
        if len(self.q_hl):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=max(0.3, min(0.9, c.left(0.6))))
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

    # ------------------------------------------------------------------ trap: option B
    def beat_trap(self, c):
        B = self.opts[1]
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        sz = 22 if PORTRAIT else 24
        self.until_at(c, "ቢ ነው", 0.1)
        self.sfx("pop", -12)
        self.play(B[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        self.until_at(c, "ሱልጣኔቶቹ", 0.1)
        chip1 = self.row_chip(1, [camel(0.36), coin(0.5), am("በንግድ ሀብታም ነበሩ", sz, color=C_ROUTE, weight=BOLD)],
                              color=C_ACC, cover=0.6)
        self.sfx("pop", -12)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=0.4)
        self.until_at(c, "ግን", 0.15)
        chip2 = self.row_chip(1, [swords(0.34), am("ንግዱ = የፉክክሩ ምክንያት", sz, color=C_WAR, weight=BOLD)],
                              color=C_ACC, cover=0.6)
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip1, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        self.until_at(c, "ምክንያት", 0.15)
        self.play(Wiggle(chip2[1][0]), Indicate(chip2[1][1], color=WHITE, scale_factor=1),
                  run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ map: the sultanates (16:9)
    MAP_C = P(-3.05, -0.08)
    MAP_W = 7.4
    PX = 3.95            # right panel centre

    def beat_map(self, c):
        head = self.header([crescent(0.8), ("የሙስሊም ሱልጣኔቶች", C_SULT),
                            lat("· Muslim sultanates", 30, color=DIM, weight=BOLD)])
        mp = self.build_map(self.MAP_W, self.MAP_C, lsize=24)
        self.mp = mp
        self.swap_header(head, rt=c.t(0.04))
        self.play(FadeIn(mp["m"]), run_time=0.4)
        n = ValueTracker(0)
        ro = self.readout("", n, "", decimals=0, color=C_SULT, size=60)
        cnt = VGroup(crescent(1.0), label2("ሱልጣኔቶች", "sultanates", C_SULT, 30, 19), ro).arrange(RIGHT, buff=0.3)
        cnt.move_to(P(self.PX, 1.9))
        where = label2("በደቡብና በምሥራቅ", "south and east", INK, 26, 18).next_to(cnt, DOWN, buff=0.35)
        self.play(FadeIn(cnt), run_time=0.25)
        order = ("shewa", "ifat", "dawaro", "bali", "hadiya", "adal")
        marks = {"shewa": "ሸዋ", "ifat": "ይፋት", "dawaro": "ደዋሮ", "bali": "ባሌ", "hadiya": "ሐድያ", "adal": "አዳል"}
        for k in order:
            self.until_at(c, marks[k], 0.12)
            self.sfx("pop", -14)
            self.frozen(cnt, FadeIn(mp["dots"][k], scale=0.4), FadeIn(mp["labs"][k], shift=UP * 0.1),
                        n.animate.set_value(n.get_value() + 1), run_time=0.3)
        self.play(FadeIn(where, shift=UP * 0.1), run_time=0.3)
        self.play(*[Indicate(d, color=WHITE, scale_factor=1.15) for d in mp["dots"].values()],
                  run_time=max(FPS, min(0.6, c.left(0.6))))
        self.side = VGroup(cnt, where)
        self.tail(c)

    # ------------------------------------------------------------------ the Zeila trade route (16:9)
    def beat_route(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([("የንግድ መስመሩ", C_ROUTE), lat("· the trade route", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        self.play(*[Indicate(d, color=C_SULT, scale_factor=1.2) for d in mp["dots"].values()], run_time=0.5)
        self.until_at(c, "ከዘይላ", 0.1)
        plab = VGroup(am("ዘይላ", 24, color=C_ROUTE, weight=BOLD), lat("Zeila", 17, color=C_ROUTE)
                      ).arrange(DOWN, buff=0.02).next_to(mp["port"], UP, buff=0.12).set_z_index(7)
        gulf = am("የኤደን ባሕረ ሰላጤ", 18, color="#93C5FD").move_to(m.ll(44.6, 12.9)).set_z_index(5)
        self.sfx("pop", -12)
        self.play(FadeIn(mp["port"], scale=0.4), FadeIn(plab, shift=DOWN * 0.1), FadeIn(gulf), run_time=0.4)
        self.play(Flash(mp["port"], color=C_ROUTE, line_length=0.18, flash_radius=0.3, num_lines=10), run_time=0.35)
        self.until_at(c, "ወደ መሐል", 0.1)
        t_draw = max(1.0, self.at(c, "የንግድ") - c.elapsed - 0.05)
        self.sfx("whoosh", -12)
        self.play(Create(mp["route"][0]), run_time=t_draw * 0.65, rate_func=linear)
        self.play(Create(mp["route"][1]), run_time=t_draw * 0.35, rate_func=linear)
        # goods legend + caravans readout on the right
        self.drop(self.side[1], rt=0.2)
        legend = VGroup(VGroup(coin(0.9), label2("ወርቅ", "gold", C_GOLD, 26, 17)).arrange(RIGHT, buff=0.25),
                        VGroup(tusk(0.9), label2("የዝሆን ጥርስ", "ivory", INK, 26, 17)).arrange(RIGHT, buff=0.25)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(P(self.PX, 0.25))
        cv = ValueTracker(0)
        ro = self.readout("", cv, "", decimals=0, color=C_ROUTE, size=52)
        cvg = VGroup(camel(0.6), label2("ቅፍለቶች", "caravans", C_ROUTE, 26, 17), ro).arrange(RIGHT, buff=0.25)
        cvg.move_to(P(self.PX, -1.55))
        rl = map_label("የንግድ መስመር", C_ROUTE, 22).move_to(m.ll(41.6, 10.75)).set_z_index(7)
        self.sfx("ding", -12)
        self.play(*[r.animate.set_stroke(width=9) for r in mp["route"]], FadeIn(rl, scale=1.2),
                  FadeIn(legend, shift=LEFT * 0.2), FadeIn(cvg), run_time=0.4)
        # goods travel the route: one token at a time
        per = max(0.5, min(0.9, (c.dur - c.elapsed - 0.5) / 3))
        toks = [coin(0.45), tusk(0.5), coin(0.45)]
        for k, tk in enumerate(toks):
            tk.move_to(mp["port"]).set_z_index(8)
            self.add(tk)
            path = mp["path_main"] if k != 1 else VMobject().set_points_smoothly(
                [m.ll(*p) for p in [ZEILA, (42.75, 10.25)] + ROUTE_SOUTH])
            self.frozen(cvg, MoveAlongPath(tk, path), cv.animate.set_value(k + 1), run_time=per,
                        rate_func=rate_functions.ease_in_out_sine)
            self.remove(tk)
        self.play(ShowPassingFlash(mp["path_main"].copy().set_stroke(WHITE, 10), time_width=0.4),
                  run_time=max(FPS, min(0.6, c.left(0.6))))
        self.side = VGroup(self.side[0], legend, cvg)
        self.route_extra = VGroup(plab, gulf, rl)
        self.tail(c)

    # ------------------------------------------------------------------ rivalry among the sultanates (16:9)
    def beat_among(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([swords(0.6), ("በራሳቸው መካከል", C_WAR), lat("· among themselves", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        self.drop(self.side, rt=0.25)
        self.year = ValueTracker(1285)
        yr = self.live_year(self.year, 28).move_to(P(self.PX, 2.55))
        meter, fill = self.rivalry_meter()
        meter.move_to(P(self.PX, 1.35))
        self.play(FadeIn(meter), run_time=0.3)
        self.add(fill)
        self.until_at(c, "ተፎካከሩ", 0.15)
        spots = [(39.95, 9.85), (41.6, 8.85), (38.75, 8.45)]
        sw = VGroup(*[swords(0.6).move_to(m.ll(*p)).set_z_index(9) for p in spots])
        self.sfx("thud", -14)
        self.play(LaggedStart(*[GrowFromCenter(s) for s in sw], lag_ratio=0.3), self.heat.animate.set_value(0.25),
                  run_time=0.9)
        self.until_at(c, "ይፋት", 0.15)
        ifat, shewa = mp["dots"]["ifat"], mp["dots"]["shewa"]
        self.sfx("pop", -12)
        self.play(FadeIn(yr, shift=DOWN * 0.15), ifat.animate.set_color(C_IFAT), mp["labs"]["ifat"].animate.set_color(C_IFAT),
                  run_time=0.4)
        blob = Ellipse(width=0.5, height=0.4, fill_color=C_IFAT, fill_opacity=0.35, stroke_color=C_IFAT,
                       stroke_width=3).move_to(ifat).set_z_index(5)
        mid = (ifat.get_center() + shewa.get_center()) / 2
        big = Ellipse(width=np.linalg.norm(ifat.get_center() - shewa.get_center()) + 0.75, height=0.9,
                      fill_color=C_IFAT, fill_opacity=0.35, stroke_color=C_IFAT, stroke_width=3)
        big.rotate(angle_of_vector(ifat.get_center() - shewa.get_center())).move_to(mid).set_z_index(5)
        self.add(blob)
        self.until_at(c, "የሸዋን", 0.1)
        self.sfx("whoosh", -12)
        self.play(Transform(blob, big), shewa.animate.set_color(C_IFAT), mp["labs"]["shewa"].animate.set_color(C_IFAT),
                  FadeOut(sw[0], scale=0.5), run_time=0.9)
        chip = pill(row_of([lat("1285", 26, color=INK, weight=BOLD), ("ይፋት", C_IFAT), lat("→", 26, weight=BOLD),
                            ("ሸዋ", C_IFAT), ("ተቆጣጠረ", INK)], 26, buff=0.15), C_IFAT).move_to(P(self.PX, 0.35))
        self.sfx("pop", -12)
        self.play(FadeIn(chip, shift=LEFT * 0.2), self.heat.animate.set_value(0.35), run_time=0.45)
        self.play(Circumscribe(chip, color=C_IFAT, buff=0.06), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.yr_ro, self.meter, self.fill = yr, meter, fill
        self.chips = VGroup(chip)
        self.among_extra = VGroup(blob, sw[1], sw[2])
        self.tail(c)

    # ------------------------------------------------------------------ with the Christian kingdom (16:9)
    def beat_christian(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([cross_icon(0.7), ("ከክርስቲያን መንግሥቱ ጋር", C_CHR),
                            lat("· with the Christian kingdom", 28, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        kg = mp["kingdom"]
        kl = VGroup(cross_icon(0.55), map_label("የክርስቲያን መንግሥት", C_CHR, 22)).arrange(RIGHT, buff=0.1)
        kl.move_to(m.ll(38.1, 12.3)).set_z_index(7)
        self.sfx("pop", -12)
        self.play(DrawBorderThenFill(kg), FadeIn(kl), FadeOut(self.among_extra[1:]), run_time=0.8)
        self.remove(*self.among_extra[1:])
        self.until_at(c, "የንግድ", 0.15)
        tgt = m.ll(41.15, 9.6)
        a1 = Arrow(kg.get_center() + DR * 0.2, tgt + UL * 0.12, buff=0.1, color=C_CHR, stroke_width=7,
                   max_tip_length_to_length_ratio=0.18).set_z_index(8)
        a2 = Arrow(mp["dots"]["adal"].get_center() + DOWN * 0.1 + RIGHT * 0.15, tgt + DR * 0.1, buff=0.1,
                   color=C_SULT, stroke_width=7, path_arc=-1.2, max_tip_length_to_length_ratio=0.25).set_z_index(8)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a1), Create(a2),
                  ShowPassingFlash(mp["path_main"].copy().set_stroke(WHITE, 10).set_z_index(9), time_width=0.5),
                  run_time=0.8)
        # repeated wars: 1332 · 1413 · 1445
        events = [((39.95, 10.75), 1332, "ዐምደ ጽዮን"), ((42.7, 10.45), 1413, "ዳዊት"), ((40.6, 8.65), 1445, "ዘርዓ ያዕቆብ")]
        self.until_at(c, "ተደጋጋሚ", 0.2)
        self.add(self.yr_ro)
        per = max(0.45, min(1.0, (c.dur - c.elapsed - 0.6) / 3))
        sws = VGroup()
        for k, (ll, y, name) in enumerate(events):
            s = swords(0.62).move_to(m.ll(*ll)).set_z_index(9)
            sws.add(s)
            ch = pill(row_of([lat(str(y), 24, color=INK, weight=BOLD), (name, C_CHR), swords(0.28)], 24, buff=0.15),
                      C_WAR).move_to(P(self.PX, -0.35 - 0.68 * k))
            self.sfx("thud", -12)
            self.frozen(self.yr_ro, GrowFromCenter(s), self.year.animate.set_value(y), FadeIn(ch, shift=LEFT * 0.2),
                        self.heat.animate.set_value(0.4 + 0.15 * (k + 1)), run_time=per)
            self.chips.add(ch)
        self.play(*[Indicate(s, color=WHITE, scale_factor=1.15) for s in sws], run_time=max(FPS, min(0.5, c.left(0.6))))
        self.chr_extra = VGroup(a1, a2, sws, kl)
        self.tail(c)

    # ------------------------------------------------------------------ the climax: 1529–1543 (16:9)
    def beat_climax(self, c):
        mp = self.mp
        m = mp["m"]
        head = self.header([swords(0.6), ("16ኛው ክፍለ ዘመን፦ ጫፍ", C_WAR),
                            lat("· the peak", 30, color=DIM, weight=BOLD)])
        self.swap_header(head, rt=c.t(0.04))
        self.drop(self.chips, self.chr_extra[0], self.chr_extra[1], rt=0.3)
        self.until_at(c, "በአስራ", 0.1)
        self.frozen(self.yr_ro, self.year.animate.set_value(1529), run_time=0.6)
        self.until_at(c, "በኢማም", 0.15)
        adal = mp["dots"]["adal"]
        arr = CurvedArrow(adal.get_center() + UP * 0.15, mp["kingdom"].get_center() + RIGHT * 0.2 + DOWN * 0.1,
                          angle=0.9, color=C_WAR, stroke_width=12, tip_length=0.32).set_z_index(10)
        imam = pill(VGroup(am("ኢማም አሕመድ (ግራኝ)", 28, color=C_WAR, weight=BOLD),
                           row_of([("ከአዳል", C_SULT), lat("· 1529–1543", 24, color=INK, weight=BOLD)], 24)
                           ).arrange(DOWN, buff=0.1), C_WAR).move_to(P(self.PX, -0.6))
        self.sfx("whoosh", -8)
        self.play(Flash(adal, color=C_WAR, line_length=0.2, flash_radius=0.35, num_lines=12), FadeIn(imam, shift=LEFT * 0.2),
                  run_time=0.45)
        t_end = max(1.0, self.at(c, "ጫፍ") - c.elapsed - 0.1)
        self.frozen(self.yr_ro, Create(arr), self.year.animate.set_value(1543), self.heat.animate.set_value(0.92),
                    mp["kingdom"].animate.set_fill(C_WAR, opacity=0.3), run_time=t_end, rate_func=smooth)
        self.until_at(c, "ጫፍ", 0.1)
        top = pill(am("ጫፍ!", 30, color=BG, weight=BOLD), C_WAR, fill=C_WAR).next_to(self.meter[1], RIGHT, buff=0.15)
        if top.get_right()[0] > config.frame_width / 2 - 0.2:
            top.next_to(self.meter[1], DOWN, buff=0.15).align_to(self.meter[1], RIGHT)
        self.sfx("thud", -10)
        self.play(self.heat.animate.set_value(1.0), FadeIn(top, scale=1.4), run_time=0.4)
        self.play(Flash(self.meter[1], color=C_WAR, line_length=0.25, flash_radius=2.4, num_lines=16),
                  run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_why(self, c, cover=0.55):
        sz = 22 if PORTRAIT else 24
        reasons = {
            "B": [coin(0.42), am("ምክንያት እንጂ ባሕርይ አይደለም", sz, color=INK, weight=BOLD)],
            "C": [crescent(0.5), am("ጠንካራና ሀብታም ነበሩ", sz, color=INK, weight=BOLD)],
            "D": [swords(0.34), am("እርስ በርስም ተዋጉ", sz, color=INK, weight=BOLD)],
        }
        self.beat_why_wrong(c, reasons, cover=cover)
        self.tail(c)

    def beat_tip(self, c):
        sz = 38
        r1 = row_of([coin(0.7), lat("trade", sz, color=C_ROUTE, weight=BOLD), lat("=", sz, weight=BOLD),
                     ("ምክንያቱ", INK), lat("(cause)", 24, color=DIM)], sz, buff=0.2)
        r2 = row_of([swords(0.5), lat("conflict", sz, color=C_WAR, weight=BOLD), lat("=", sz, weight=BOLD),
                     ("ባሕርዩ", INK), lat("(nature)", 24, color=DIM)], sz, buff=0.2)
        r3 = row_of([lat("'nature of relation'", 32, color=C_ACC, weight=BOLD), lat("→", 32, weight=BOLD),
                     ("ባሕርዩን ፈልጉ", C_ACC)], 32, buff=0.2)
        g = self.card("የፈተና ምክር", [r1, r2, r3])
        box, content = g
        for m in content[1:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        self.until_at(c, "ንግዱ", 0.15)
        self.sfx("pop", -12)
        self.play(content[1].animate.set_opacity(1), run_time=0.45)
        self.until_at(c, "ጥያቄው", 0.15)
        self.sfx("pop", -12)
        self.play(content[2].animate.set_opacity(1), run_time=0.45)
        self.until_at(c, "የግንኙነቱን", 0.15)
        self.sfx("pop", -12)
        self.play(content[3].animate.set_opacity(1), run_time=0.45)
        self.play(Circumscribe(content[2], color=C_ACC, buff=0.08), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok: the route was the prize (portrait)
    def beat_tt_route(self, c):
        head = self.header([("የንግድ መስመሩ", C_ROUTE), lat("=", 40, weight=BOLD), ("ሽልማቱ", C_ACC)], size=40)
        mp = self.build_map(6.2, P(L["cx"], 1.65), labels=False)
        m = mp["m"]
        kl = map_label("የክርስቲያን መንግሥት", C_CHR, 20).move_to(m.ll(38.2, 12.6)).set_z_index(7)
        sl = map_label("ሱልጣኔቶች", C_SULT, 22).move_to(m.ll(41.0, 7.3)).set_z_index(7)
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(m), FadeIn(mp["kingdom"]), FadeIn(kl),
                  *[FadeIn(d, scale=0.5) for d in mp["dots"].values()], FadeIn(sl), FadeIn(mp["port"]),
                  run_time=c.t(0.1))
        self.hdr = head
        self.sfx("whoosh", -12)
        self.play(Create(mp["route"][0]), Create(mp["route"][1]), run_time=c.t(0.14), rate_func=linear)
        cs = VGroup(*[coin(0.42).move_to(m.ll(*p)).set_z_index(9) for p in ((42.5, 9.9), (40.8, 9.8), (40.5, 7.5))])
        prize = pill(row_of([coin(0.55), ("ሽልማቱ", C_ACC), lat("· the prize", 22, color=DIM)], 28, buff=0.15),
                     C_ACC).move_to(P(L["cx"], -1.45))
        self.sfx("ding", -12)
        self.play(*[r.animate.set_stroke(width=9) for r in mp["route"]],
                  LaggedStart(*[FadeIn(x, scale=0.4) for x in cs], lag_ratio=0.25), FadeIn(prize, shift=UP * 0.15),
                  run_time=0.8)
        self.play(ShowPassingFlash(mp["path_main"].copy().set_stroke(WHITE, 10).set_z_index(10), time_width=0.5),
                  run_time=max(FPS, min(0.8, self.at(c, "ለእሱ") - c.elapsed - 0.1)))
        self.until_at(c, "ለእሱ", 0.1)
        tgt = m.ll(41.15, 9.6)
        a1 = Arrow(mp["kingdom"].get_center() + DR * 0.15, tgt + UL * 0.1, buff=0.1, color=C_CHR, stroke_width=8,
                   max_tip_length_to_length_ratio=0.2).set_z_index(8)
        a2 = Arrow(m.ll(41.2, 7.6), tgt + DOWN * 0.12, buff=0.1, color=C_SULT, stroke_width=8,
                   max_tip_length_to_length_ratio=0.2).set_z_index(8)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.5)
        self.until_at(c, "ተዋጉም", 0.15)
        sws = VGroup(*[swords(0.7).move_to(m.ll(*p)).set_z_index(10) for p in ((39.95, 10.75), (42.6, 10.4),
                                                                                (40.6, 8.6))])
        fight = pill(row_of([crescent(0.6), swords(0.45), cross_icon(0.55), ("ተዋጉ!", C_WAR)], 30, buff=0.2),
                     C_WAR).move_to(P(L["cx"], -1.45))
        self.sfx("thud", -10)
        self.play(LaggedStart(*[GrowFromCenter(s) for s in sws], lag_ratio=0.2), FadeOut(prize, shift=UP * 0.15),
                  FadeIn(fight, shift=UP * 0.15), run_time=0.6)
        self.play(*[Indicate(s, color=WHITE, scale_factor=1.15) for s in sws], run_time=max(FPS, min(0.5, c.left(0.6))))
        self.tail(c)


def reset_card(scene):
    for r in scene.opts:
        r.set_opacity(1)
        r[0].set_stroke(DIM, width=2.5)


# =============================================================== YouTube 16:9
class YouTube(Q10):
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
        with self.cue("map") as c:
            self.clear(c.t(0.04))
            self.beat_map(c)
        with self.cue("route") as c:
            self.beat_route(c)
        with self.cue("among") as c:
            self.beat_among(c)
        with self.cue("christian") as c:
            self.beat_christian(c)
        with self.cue("climax") as c:
            self.beat_climax(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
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
            self.beat_next(c, 11, "የኦቶማን ቱርኮችና ሜዲትራኒያን")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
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
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=max(FPS, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_route") as c:
            self.clear(c.t(0.04))
            self.beat_tt_route(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "A", VERDICT)
        with self.cue("why") as c:
            self.beat_why(c, cover=0.6)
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
