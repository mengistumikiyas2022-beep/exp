"""2017 E.C. Geography · Question 10 — the manifestation of globalization in developing countries: it encourages them
to remove tariff restrictions from their market (B).

No key is published for this paper; answer determined independently (see question.md): globalization reaches
developing countries above all as trade liberalization (tariffs and quotas lowered, markets opened to imports and
foreign investment). A reverses the direction of investment, C talks about the past, D is the opposite.
What the animation shows:
    * HOOK: "Globalization" over two neutral panels — a tariff wall in front of a developing-country market with a
      dashed "comes down?" arrow, and a factory on a dashed arrow from a village to a city ("to the rich countries?").
      Both carry a "?"; neither is marked.
    * TRAP: option A is boxed; its chip agrees that setting up industry sounds good, then shows the arrow
      developing → developed, which flips round ("the direction is reversed").
    * FDI: developed and developing countries side by side; the A-arrow is crossed out, a violet FDI arrow runs the
      other way and three company factories slide along it into the developing country (live factory counter).
    * PARK: example — a map pin at Hawassa, three foreign-company sheds in an industrial park; T-shirts come off the
      line and stack up for export.
    * DEFINE: a globe ringed by six countries; trade (lime), investment (gold) and technology (cyan) links are drawn
      one kind at a time with a live link counter, then the whole web pulses — globalization = being tied together.
    * TARIFF: a crate from abroad heads for a developing-country market, gets a "+35 %" tax tag at the border, and a
      brick tariff wall rises there and stops the trade (live tariff readout 35 %).
    * LIBERAL: globalization → trade liberalization: the readout runs 35 → 20 → 5 → 0 % as the wall loses its rows;
      goods, capital and technology flow in, coffee flows out, the market is "open".
    * WHY: A arrow points the other way (factories come TO developing countries), C is the past, D a wall going up
      (the opposite).
Colours: developed blue · developing amber · tariff wall orange · factories / FDI violet · goods lime · capital gold ·
technology cyan · globalization pink · option key words peach; correct yellow, wrong red marks from the kit.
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
from thumbnails import (C_CASH, C_DEV, C_FDI, C_GLOB, C_GOODS, C_KEY, C_RICH, C_TECH, C_WALL,  # noqa: E402
                        brick_wall, chip, city, coin, crate, factory, globe, pin, tshirt, village)

SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]
FPS = 1 / 30

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["Globalization = መተሳሰር",
         "የታሪፍ ግድግዳው ይወርዳል (tariff ↓)",
         "መልሱ B"]
RECAP_MARKS = ("ግሎባላይዜሽን", "የታሪፍ", "መልሱ")

_vs.SUB_COLOURS += [(r"[Gg]lobalization", C_GLOB), (r"trade liberalization", C_GLOB), (r"[Tt]ariff", C_WALL),
                    (r"trade barriers|barrier", C_WALL), (r"multinationals · FDI|FDI", C_FDI),
                    (r"developing countries", C_DEV), (r"developed countries", C_RICH)]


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


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q10"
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
                c.onsets = [self.at(c, m, 0.0) for m in ("ፋብሪካዎቹ", "ያለፈው", "ግሎባላይዜሽን")]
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

    # ------------------------------------------------------------------ hook: tariff wall or factories?
    def wall_scene(self, w, h):
        """plate with goods from abroad · a tariff wall · a developing-country market (neutral)."""
        pl = plate(w, h)
        c0 = pl.get_center()
        wall = brick_wall(5, 3, 0.36, 0.22).move_to(c0 + LEFT * 0.45 + DOWN * 0.25)
        vil = village(1.0).move_to(c0 + RIGHT * (w / 2 - 1.0)).align_to(wall, DOWN)
        bx = crate(0.85).move_to(c0 + LEFT * (w / 2 - 0.65)).align_to(wall, DOWN)
        lab = label2("የታሪፍ ግድግዳ", "tariff wall", INK, 26, 18).next_to(pl.get_top(), DOWN, buff=0.15)
        down = DashedVMobject(Arrow(UP * 0.45, DOWN * 0.45, buff=0, color=INK, stroke_width=6), num_dashes=6)
        down.next_to(wall, RIGHT, buff=0.12).shift(DOWN * 0.1)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(down, UP, buff=0.05)
        g = VGroup(pl, wall, vil, bx, lab, down, qm)
        g.parts = dict(pl=pl, wall=wall, vil=vil, bx=bx, lab=lab, down=down, qm=qm)
        return g

    def factory_scene(self, w, h):
        """plate with a village, a city and a factory on a dashed arrow village → city (neutral)."""
        pl = plate(w, h)
        c0 = pl.get_center()
        vil = village(0.9).move_to(c0 + LEFT * (w / 2 - 0.95) + DOWN * (h / 2 - 0.55))
        cty = city(0.85).move_to(c0 + RIGHT * (w / 2 - 0.85)).align_to(vil, DOWN)
        arr = DashedVMobject(Arrow(vil.get_right() + UP * 0.35, cty.get_left() + UP * 0.35, buff=0.15, color=INK,
                                   stroke_width=6), num_dashes=12)
        fac = factory(0.55).move_to(vil.get_top() + UP * 0.45)
        lab = label2("ፋብሪካዎች ወደ ሀብታም አገሮች", "factories → rich countries", INK, 26, 18)
        lab.next_to(pl.get_top(), DOWN, buff=0.15)
        qm = lat("?", 54, color=C_ACC, weight=BOLD).next_to(cty, UP, buff=0.08)
        g = VGroup(pl, vil, cty, arr, fac, lab, qm)
        g.parts = dict(pl=pl, vil=vil, cty=cty, arr=arr, fac=fac, lab=lab, qm=qm)
        return g

    def beat_hook(self, c):
        gl = globe(0.9 if PORTRAIT else 1.0)
        tt = lat("GLOBALIZATION", 60 if PORTRAIT else 66, color=C_GLOB, weight=BOLD)
        title = VGroup(gl, tt).arrange(RIGHT, buff=0.3)
        fit(title, L["max_w"])
        if PORTRAIT:
            title.move_to(P(L["cx"], 4.75))
            A, B = self.wall_scene(5.6, 2.75), self.factory_scene(5.6, 2.75)
            A.move_to(P(L["cx"], 2.35))
            B.move_to(P(L["cx"], -0.95))
            vs = am("ወይስ", 34, color=C_ACC, weight=BOLD).move_to(P(L["cx"], 0.7)).set_z_index(5)
        else:
            title.move_to(P(0, 2.95))
            A, B = self.wall_scene(5.3, 3.3), self.factory_scene(5.3, 3.3)
            A.move_to(P(-3.6, -0.35))
            B.move_to(P(3.6, -0.35))
            vs = am("ወይስ", 40, color=C_ACC, weight=BOLD).move_to(P(0, -0.35))
        a, b = A.parts, B.parts
        self.sfx("whoosh", -8)
        self.play(GrowFromCenter(gl), FadeIn(tt, shift=UP * 0.2), run_time=min(0.8, max(0.4, c.t(0.08))))
        self.play(Rotate(gl[3], angle=PI, axis=UP), run_time=0.6)
        self.until_at(c, "የታሪፍ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(a["pl"]), FadeIn(a["lab"], shift=DOWN * 0.1), FadeIn(a["vil"]), FadeIn(a["bx"]),
                  run_time=0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in a["wall"].rows], lag_ratio=0.25),
                  run_time=0.6)
        self.until_at(c, "ያወርዳል", 0.1)
        self.play(Create(a["down"]), FadeIn(a["qm"], scale=0.5), run_time=0.45)
        self.until_at(c, "ወይስ", 0.1)
        self.sfx("pop", -12)
        self.play(FadeIn(vs, scale=1.3), FadeIn(b["pl"]), FadeIn(b["lab"], shift=DOWN * 0.1), FadeIn(b["vil"]),
                  FadeIn(b["cty"]), FadeIn(b["fac"], shift=UP * 0.15), run_time=0.45)
        self.until_at(c, "ወደ ሀብታም", 0.1)
        self.sfx("whoosh", -14)
        self.play(Create(b["arr"]), b["fac"].animate.move_to(b["arr"].get_center() + UP * 0.45), run_time=0.7)
        self.play(FadeIn(b["qm"], scale=0.5), run_time=0.3)
        self.play(Wiggle(a["qm"]), Wiggle(b["qm"]), run_time=max(0.3, min(0.9, c.left(0.7))))
        self.hook = VGroup(title, A, B, vs)
        self.tail(c)

    # ------------------------------------------------------------------ question card
    KEY = {"A": ("developed",), "B": ("tariff",), "C": ("past",), "D": ("barriers",)}

    def card_in(self):
        self.build_question(Q, highlight=("manifestation",))
        for g in self.q_hl:
            g.set_color(C_ACC)
        for line in self.q_stem:
            g = find_word(line, "developing")
            if g is not None:
                g.set_color(C_DEV)
                break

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
        self.until_at(c, "መገለጫ", 0.1)
        if len(self.q_hl):
            self.sfx("pop", -12)
            self.play(Circumscribe(self.q_hl, color=C_ACC, buff=0.06), run_time=max(0.3, min(0.9, c.left(0.6))))
        self.tail(c)

    def beat_opt(self, c, k):
        i = "ABCD".index(k)
        row = self.opts[i]
        self.sfx("pop", -14)
        self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
        for j in range(i):
            self.opts[j][0].set_stroke(DIM, width=2.5)
        g = self.row_words(row, self.KEY[k])
        self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.45)
        self.wait(max(FPS, c.t(0.35) - c.elapsed))
        if len(g):
            self.play(g.animate.set_color(C_KEY), run_time=0.4)
        self.tail(c)

    # ------------------------------------------------------------------ trap: option A
    def beat_trap(self, c):
        A = self.opts[0]
        for r in self.opts:
            r[0].set_stroke(DIM, width=2.5)
        sz = 22 if PORTRAIT else 24
        self.until_at(c, "ኤ ነው", 0.1)
        self.sfx("pop", -12)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), run_time=0.35)
        self.until_at(c, "ኢንዱስትሪ", 0.1)
        chip1 = self.row_chip(0, [factory(0.32), am("ጥሩ ይመስላል", sz, color=C_ACC, weight=BOLD),
                                  lat("…", sz, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.6)
        self.sfx("pop", -12)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=0.4)
        self.until_at(c, "ግን", 0.15)
        arr = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=C_FDI, stroke_width=6, tip_length=0.16,
                    max_tip_length_to_length_ratio=0.4)
        chip2 = self.row_chip(0, [VGroup(village(0.36), am("ታዳጊ", sz - 4, color=C_DEV, weight=BOLD)
                                         ).arrange(DOWN, buff=0.02), arr,
                                  VGroup(city(0.3), am("የበለጸጉ", sz - 4, color=C_RICH, weight=BOLD)
                                         ).arrange(DOWN, buff=0.02),
                                  lat("?", sz + 8, color=C_ACC, weight=BOLD)], color=C_ACC, cover=0.6)
        arr = chip2[1][1]
        self.sfx("whoosh", -12)
        self.play(FadeOut(chip1, shift=UP * 0.15), FadeIn(chip2, shift=UP * 0.15), run_time=0.4)
        self.until_at(c, "ተገልብጧል", 0.15)
        self.sfx("boing", -12)
        self.play(Rotate(arr, angle=PI), run_time=0.6)
        self.play(Wiggle(chip2[1][3]), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ FDI: the real direction (16:9)
    def beat_fdi(self, c):
        head = self.header([("በእውነቱ", C_FDI), lat("· the real direction", 32, color=C_FDI, weight=BOLD)])
        rich = city(1.5).move_to(P(-4.6, 0.55))
        dev = village(1.7).move_to(P(4.6, 0.4)).align_to(rich, DOWN)
        rl = label2("የበለጸጉ አገሮች", "developed countries", C_RICH).next_to(rich, DOWN, buff=0.2)
        dl = label2("ታዳጊ አገሮች", "developing countries", C_DEV).next_to(dev, DOWN, buff=0.2)
        self.swap_header(head, rt=c.t(0.04))
        self.play(FadeIn(rich, shift=UP * 0.2), FadeIn(rl), FadeIn(dev, shift=UP * 0.2), FadeIn(dl), run_time=0.5)
        # the A-arrow (developing → developed), crossed out
        ga = DashedVMobject(Arrow(dev.get_left() + DOWN * 0.15 + LEFT * 0.1, rich.get_right() + DOWN * 0.15
                                  + RIGHT * 0.1, buff=0.2, color=DIM, stroke_width=6), num_dashes=22)
        gtag = VGroup(self.badge("A", color=DIM, size=22), lat("?", 30, color=DIM, weight=BOLD)
                      ).arrange(RIGHT, buff=0.1).next_to(ga, DOWN, buff=0.12)
        self.play(Create(ga), FadeIn(gtag), run_time=0.5)
        cross = VGroup(Line(gtag.get_corner(UL), gtag.get_corner(DR), color=C_BAD, stroke_width=6),
                       Line(gtag.get_corner(DL), gtag.get_corner(UR), color=C_BAD, stroke_width=6))
        self.sfx("wrong", -16)
        self.play(Create(cross), ga.animate.set_opacity(0.3), run_time=0.35)
        # FDI arrow developed → developing, companies slide along it
        self.until_at(c, "ኩባንያዎች", 0.2)
        fa = Arrow(rich.get_right() + UP * 0.75, dev.get_left() + UP * 0.75, buff=0.2, color=C_FDI, stroke_width=9)
        ftag = VGroup(lat("FDI", 32, color=C_FDI, weight=BOLD), am("· multinationals", 22, color=C_FDI)
                      ).arrange(RIGHT, buff=0.12).next_to(fa, UP, buff=0.12)
        facs = VGroup(*[factory(0.6) for _ in range(3)]).arrange(RIGHT, buff=0.15)
        facs.move_to(rich.get_top() + UP * 0.55).set_z_index(5)
        self.sfx("whoosh", -10)
        self.play(GrowArrow(fa), FadeIn(ftag, shift=DOWN * 0.1), LaggedStart(*[FadeIn(f, scale=0.5) for f in facs],
                                                                             lag_ratio=0.2), run_time=0.6)
        n = ValueTracker(0)
        ro = self.readout("", n, "", decimals=0, color=C_FDI, size=46)
        rog = VGroup(am("ፋብሪካ", 26, color=C_FDI, weight=BOLD), ro).arrange(RIGHT, buff=0.15)
        rog.next_to(dl, DOWN, buff=0.18)
        self.play(FadeIn(rog), run_time=0.25)
        self.until_at(c, "በታዳጊ", 0.25)
        slots = [dev.get_top() + UP * 0.6 + RIGHT * dx for dx in (-0.85, 0.0, 0.85)]
        rt = max(0.35, min(0.6, (self.at(c, "የሚከፍቱት") - c.elapsed) / 3))
        for f, s in zip(facs, slots):
            self.sfx("pop", -14)
            self.frozen(rog, f.animate(path_arc=-0.5).move_to(s), n.animate.set_value(n.get_value() + 1),
                        run_time=rt)
        self.play(Flash(dev, color=C_FDI, line_length=0.3, flash_radius=1.3, num_lines=14),
                  Circumscribe(rog, color=C_FDI, buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ example: Hawassa industrial park (16:9)
    def beat_park(self, c):
        head = self.header([pin(0.45), ("ምሳሌ፦ ሀዋሳ ኢንዱስትሪ ፓርክ", C_FDI),
                            lat("· Hawassa Industrial Park", 26, color=DIM, weight=BOLD)], size=38)
        self.swap_header(head, rt=c.t(0.05))
        ground = Rectangle(width=8.4, height=0.16, fill_color="#334155", fill_opacity=1, stroke_width=0
                           ).move_to(P(-1.6, -1.3))
        xs = (-4.6, -1.6, 1.4)
        sheds = VGroup(*[factory(1.3).move_to(P(x, 0.0)).align_to(ground, DOWN).shift(UP * 0.16) for x in xs])
        tags = VGroup(*[VGroup(am("የውጭ ኩባንያ", 20, color=C_FDI, weight=BOLD), lat("foreign company", 15, color=DIM)
                               ).arrange(DOWN, buff=0.02).next_to(s, UP, buff=0.12) for s in sheds])
        park = VGroup(am("ኢንዱስትሪ ፓርክ", 24, color=DIM, weight=BOLD), lat("industrial park", 17, color=DIM)
                      ).arrange(RIGHT, buff=0.15).next_to(ground, DOWN, buff=0.15)
        self.play(FadeIn(ground), LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in sheds], lag_ratio=0.2),
                  FadeIn(park), run_time=0.8)
        self.until_at(c, "የውጭ", 0.1)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in tags], lag_ratio=0.2), run_time=0.6)
        self.until_at(c, "ልብስ", 0.15)
        # export stack on the right
        box = RoundedRectangle(corner_radius=0.14, width=2.3, height=2.2, stroke_color=C_GOODS, stroke_width=3,
                               fill_color=C_PANEL, fill_opacity=1).move_to(P(4.9, -0.45))
        bl = VGroup(am("ወደ ውጭ ገበያ", 22, color=C_GOODS, weight=BOLD), lat("export ↗", 18, color=DIM)
                    ).arrange(DOWN, buff=0.02).next_to(box, DOWN, buff=0.12)
        belt = Arrow(P(2.3, -0.95), box.get_left() + DOWN * 0.5, buff=0.1, color=C_GOODS, stroke_width=6)
        self.play(FadeIn(box), FadeIn(bl), GrowArrow(belt), run_time=0.4)
        cols = ("#F8FAFC", "#FDE68A", "#93C5FD", "#FCA5A5", "#A7F3D0", "#F8FAFC")
        shirts = VGroup()
        targets = [box.get_center() + P(dx, dy) for dy in (0.45, -0.2) for dx in (-0.6, 0.0, 0.6)]
        per = max(0.2, min(0.4, (c.dur - c.elapsed - 0.5) / 6))
        for k, (col, tgt) in enumerate(zip(cols, targets)):
            s = tshirt(0.55, col).move_to(sheds[k % 3].get_center()).set_z_index(6)
            self.add(s)
            shirts.add(s)
            self.play(s.animate(path_arc=-0.6).move_to(tgt), run_time=per)
        self.play(Circumscribe(box, color=C_GOODS, buff=0.06), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ definition: countries tied together
    def beat_define(self, c):
        head = self.header([lat("Globalization", 40, color=C_GLOB, weight=BOLD), ("= መተሳሰር", INK)])
        self.swap_header(head, rt=c.t(0.04))
        if PORTRAIT:
            cc, rx, ry = P(L["cx"], 1.8), 2.4, 2.4
        else:
            cc, rx, ry = P(0.6, -0.05), 3.4, 2.05
        gl = globe(1.5).move_to(cc)
        angs = [PI / 2 + k * TAU / 6 for k in range(6)]
        pts = [cc + P(rx * np.cos(a), ry * np.sin(a)) for a in angs]
        dots = VGroup(*[Dot(p, radius=0.2, color=(C_RICH if k % 2 == 0 else C_DEV)).set_z_index(6)
                        for k, p in enumerate(pts)])
        rings = VGroup(*[Circle(radius=0.3, color=d.get_color(), stroke_width=3).move_to(d) for d in dots])
        self.sfx("pop", -12)
        self.play(GrowFromCenter(gl), LaggedStart(*[FadeIn(VGroup(d, r), scale=0.5) for d, r in zip(dots, rings)],
                                                  lag_ratio=0.12), run_time=0.8)
        sets = [((0, 2), (1, 4), (3, 5), (0, 3)),
                ((0, 1), (2, 4), (1, 5), (2, 5)),
                ((1, 2), (3, 4), (4, 5), (0, 4))]
        cols = (C_GOODS, C_CASH, C_TECH)
        icons = (crate(0.7), coin(0.9), chip(1.05))
        names = (("ንግድ", "trade"), ("ኢንቨስትመንት", "investment"), ("ቴክኖሎጂ", "technology"))
        legend = VGroup(*[VGroup(ic, label2(a, e, col, 26, 17).set_color(col)).arrange(RIGHT, buff=0.2)
                          for ic, (a, e), col in zip(icons, names, cols)])
        for g in legend:
            g[1][1].set_color(DIM)
        legend.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        nlinks = ValueTracker(0)
        ro = self.readout("", nlinks, "", decimals=0, color=C_GLOB, size=46)
        rog = VGroup(label2("ትስስሮች", "links", C_GLOB, 26, 17), ro).arrange(RIGHT, buff=0.2)
        if PORTRAIT:
            legend.arrange(RIGHT, buff=0.3)
            fit(legend, L["max_w"])
            legend.move_to(P(L["cx"], -1.25))
            rog.move_to(P(L["cx"], -2.3))
        else:
            legend.move_to(P(-5.6, -0.1))
            rog.move_to(P(5.7, 1.9))
        for g in legend:
            g.set_opacity(0.0)
        self.add(legend)
        self.play(FadeIn(rog), run_time=0.25)
        self.links = VGroup()
        for k, (mk, prs, col) in enumerate(zip(("በንግድ", "በኢንቨስትመንትና", "በቴክኖሎጂ"), sets, cols)):
            self.until_at(c, mk, 0.1)
            ls = VGroup(*[Line(pts[a], pts[b], color=col, stroke_width=5).shift(
                (UP + RIGHT) * 0.05 * (k - 1)) for a, b in prs]).set_z_index(2)
            self.sfx("pop", -12)
            self.frozen(rog, legend[k].animate.set_opacity(1), LaggedStart(*[Create(x) for x in ls], lag_ratio=0.2),
                        nlinks.animate.set_value(nlinks.get_value() + len(prs)), run_time=0.75)
            self.links.add(ls)
        self.until_at(c, "እየተሳሰሩ", 0.1)
        self.sfx("sparkle", -12)
        self.play(*[Indicate(ls, color=WHITE, scale_factor=1.0) for ls in self.links],
                  Flash(gl, color=C_GLOB, line_length=0.35, flash_radius=1.0, num_lines=16),
                  Circumscribe(head, color=C_GLOB, buff=0.08), run_time=max(0.5, min(1.2, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ tariff: a tax that works like a wall (16:9)
    BX = 0.9            # the border

    def beat_tariff(self, c):
        head = self.header([lat("Tariff", 40, color=C_WALL, weight=BOLD),
                            ("= ከውጭ በሚገባ ዕቃ ላይ የሚጣል ቀረጥ", INK)], size=34)
        self.swap_header(head, rt=c.t(0.04))
        y0 = -0.55
        world = city(1.25).move_to(P(-5.6, 0.25)).align_to(P(0, y0 - 0.5), DOWN)
        wl = label2("ውጭ", "abroad", C_RICH, 26, 17).next_to(world, DOWN, buff=0.15)
        mkt = village(1.6).move_to(P(4.9, 0.2)).align_to(world, DOWN)
        ml = label2("የታዳጊ አገር ገበያ", "developing-country market", C_DEV, 26, 17).next_to(mkt, DOWN, buff=0.15)
        border = DashedLine(P(self.BX, 2.55), P(self.BX, -2.05), dash_length=0.15, color=DIM, stroke_width=3)
        bl = am("ድንበር · border", 20, color=DIM).next_to(border, DOWN, buff=0.06)
        self.play(FadeIn(world), FadeIn(wl), FadeIn(mkt), FadeIn(ml), Create(border), FadeIn(bl), run_time=0.5)
        bx = crate(0.95).move_to(P(-3.9, y0))
        self.until_at(c, "ከውጭ", 0.1)
        self.play(FadeIn(bx, shift=RIGHT * 0.3), run_time=0.3)
        self.play(bx.animate.move_to(P(self.BX - 0.75, y0)), run_time=0.65, rate_func=rate_functions.ease_out_sine)
        self.T = ValueTracker(35)
        ro = self.readout("", self.T, "%", decimals=0, color=C_WALL, size=50)
        rog = VGroup(label2("ታሪፍ", "tariff", C_WALL, 28, 18), ro).arrange(RIGHT, buff=0.2).move_to(P(4.9, 2.5))
        self.until_at(c, "ቀረጥ", 0.15)
        tag = VGroup(RoundedRectangle(corner_radius=0.1, width=1.1, height=0.48, fill_color=C_WALL, fill_opacity=1,
                                      stroke_color="#1E293B", stroke_width=2),
                     lat("+35 %", 24, color="#1E293B", weight=BOLD))
        tag[1].move_to(tag[0])
        tag.next_to(bx, UP, buff=0.1).set_z_index(7)
        self.sfx("thud", -12)
        self.play(FadeIn(tag, scale=1.6), FadeIn(rog, shift=LEFT * 0.2), run_time=0.4)
        more = VGroup(*[crate(0.8).move_to(P(-4.6 + 0.9 * k, y0 - 0.85)) for k in range(2)])
        self.play(FadeIn(more, shift=RIGHT * 0.3), run_time=0.3)
        self.play(more[0].animate.move_to(P(self.BX - 0.75, y0 - 0.9)), more[1].animate.move_to(P(self.BX - 1.65, y0 - 0.9)),
                  rate_func=rate_functions.ease_out_sine, run_time=0.6)
        wall = brick_wall(8, 3, 0.42, 0.27).move_to(P(self.BX + 0.1, 0.0)).align_to(P(0, -1.9), DOWN)
        wall.set_z_index(4)
        stop = VGroup(x_mark(r=0.2), am("ንግድ ይታገዳል", 24, color=C_BAD, weight=BOLD)).arrange(RIGHT, buff=0.12)
        stop.next_to(tag, LEFT, buff=0.25)
        self.until_at(c, "ግድግዳ", 0.25)
        self.sfx("thud", -14)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.25) for r in wall.rows], lag_ratio=0.25), run_time=0.7)
        self.sfx("wrong", -16)
        self.play(FadeIn(stop, shift=UP * 0.1), run_time=0.3)
        self.play(Wiggle(VGroup(bx, tag)), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tw = dict(world=world, mkt=mkt, wall=wall, crates=VGroup(bx, *more), tag=tag, stop=stop, rog=rog, y0=y0)
        self.tail(c)

    def beat_liberal(self, c):
        tw = self.tw
        head = self.header([lat("Globalization", 36, color=C_GLOB, weight=BOLD), lat("→", 36, weight=BOLD),
                            lat("trade liberalization", 36, color=C_GLOB, weight=BOLD)])
        gl = globe(0.7).next_to(head, LEFT, buff=0.2)
        head.add(gl)
        fit(head, L["max_w"] - 0.3)
        self.swap_header(head, rt=c.t(0.05))
        rows = tw["wall"].rows

        def drop_rows(rs, to, rt):
            anims = [r.animate.shift(DOWN * 0.6).set_opacity(0) for r in rs]
            self.sfx("thud", -16)
            self.frozen(tw["rog"], *anims, self.T.animate.set_value(to), run_time=rt)
            self.remove(*rs)

        self.until_at(c, "ታሪፍ", 0.2)
        self.play(FadeOut(tw["stop"]), run_time=0.25)
        drop_rows(list(reversed(rows[5:])), 20, 0.55)
        drop_rows(list(reversed(rows[2:5])), 5, 0.55)
        drop_rows(list(reversed(rows[:2])), 0, 0.5)
        self.play(FadeOut(tw["tag"], shift=UP * 0.2), tw["rog"].animate.set_color(C_GOODS), run_time=0.3)
        self.until_at(c, "ገበያቸውን", 0.15)
        y0 = tw["y0"]
        mk = tw["mkt"]
        # goods in (the three waiting crates), capital and technology in, coffee out
        cn, ch = coin(1.0).move_to(P(-3.6, 1.0)), chip(1.1).move_to(P(-4.4, 1.0))
        coffee = VGroup(RoundedRectangle(corner_radius=0.12, width=0.55, height=0.65, fill_color="#92400E",
                                         fill_opacity=1, stroke_color="#1E293B", stroke_width=3),
                        am("ቡና", 18, color=WHITE, weight=BOLD))
        coffee[1].move_to(coffee[0])
        coffee.move_to(mk.get_left() + LEFT * 0.4 + UP * 1.25)
        self.play(FadeIn(cn), FadeIn(ch), FadeIn(coffee), run_time=0.25)
        dest = [mk.get_left() + RIGHT * 0.2 + P(0.35 * k, -0.15 + 0.1 * k) for k in range(3)]
        self.sfx("whoosh", -12)
        self.play(*[b.animate.move_to(d).scale(0.7) for b, d in zip(tw["crates"], dest)],
                  cn.animate.move_to(mk.get_top() + UP * 0.3 + LEFT * 0.3),
                  ch.animate.move_to(mk.get_top() + UP * 0.3 + RIGHT * 0.35),
                  coffee.animate.move_to(tw["world"].get_right() + RIGHT * 0.5 + UP * 0.6),
                  run_time=1.1, rate_func=rate_functions.ease_in_out_sine)
        two = VGroup(Arrow(P(-2.5, 1.85), P(3.0, 1.85), buff=0, color=C_GOODS, stroke_width=6),
                     Arrow(P(3.0, 1.45), P(-2.5, 1.45), buff=0, color="#D97706", stroke_width=6))
        op = VGroup(RoundedRectangle(corner_radius=0.12, width=2.3, height=0.6, fill_color=C_PANEL, fill_opacity=1,
                                     stroke_color=C_GOODS, stroke_width=3),
                    am("ገበያው ክፍት · open", 24, color=C_GOODS, weight=BOLD))
        op[1].move_to(op[0])
        op.next_to(mk, UP, buff=0.7)
        self.sfx("ding", -12)
        self.play(GrowArrow(two[0]), GrowArrow(two[1]), FadeIn(op, scale=1.2), run_time=0.5)
        self.play(Circumscribe(op, color=C_GOODS, buff=0.06), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal
    def beat_why(self, c):
        sz = 22 if PORTRAIT else 24
        reasons = {
            "A": [factory(0.3), lat("→", sz + 4, color=C_FDI, weight=BOLD), village(0.34),
                  am("ወደ ታዳጊ አገሮች", sz, color=INK, weight=BOLD)],
            "C": [am("ያለፈ ጊዜ · past", sz, color=INK, weight=BOLD), lat("≠", sz + 4, color=C_BAD, weight=BOLD),
                  am("አሁን", sz, color=INK, weight=BOLD)],
            "D": [brick_wall(3, 3, 0.16, 0.1), lat("↑", sz + 6, color=C_WALL, weight=BOLD),
                  am("= ተቃራኒው", sz, color=INK, weight=BOLD)],
        }
        self.beat_why_wrong(c, reasons, cover=0.6)
        self.tail(c)

    def beat_tip(self, c):
        sz = 34
        l1 = row_of([lat("Globalization", sz, color=C_GLOB, weight=BOLD), lat("→", sz, weight=BOLD),
                     ("ድንበሮችን ይከፍታል", INK), brick_wall(2, 3, 0.2, 0.13),
                     lat("↓", sz, color=C_GOODS, weight=BOLD)], sz, buff=0.2)
        l2 = row_of([("'እንቅፋት ይፈጥራል'", C_WALL), lat("→", sz, weight=BOLD), ("ተቃራኒ", C_BAD), x_mark(r=0.2)],
                    sz, buff=0.2)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.1))
        self.until_at(c, "ግሎባላይዜሽን", 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "እንቅፋት", 0.15)
        self.sfx("pop", -12)
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(content[2], color=C_ACC, buff=0.08), run_time=max(FPS, min(0.9, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok: the wall comes down (portrait)
    def beat_tt_wall(self, c):
        head = self.header([lat("trade liberalization", 40, color=C_GLOB, weight=BOLD)], size=40)
        world = city(1.1).move_to(P(L["cx"] - 1.5, 3.55))
        wl = label2("ውጭ", "abroad", C_RICH, 24, 16).next_to(world, RIGHT, buff=0.25)
        mkt = village(1.5).move_to(P(L["cx"] - 1.2, -1.45))
        ml = label2("ታዳጊ አገር ገበያ", "developing market", C_DEV, 24, 16).next_to(mkt, RIGHT, buff=0.25)
        wall = brick_wall(5, 9, 0.5, 0.28).move_to(P(L["cx"], 1.1))
        fit(wall, L["max_w"] - 0.4)
        T = ValueTracker(35)
        ro = self.readout("", T, "%", decimals=0, color=C_WALL, size=50)
        rog = VGroup(label2("ታሪፍ", "tariff", C_WALL, 26, 16), ro).arrange(RIGHT, buff=0.2)
        rog.move_to(P(L["cx"] + 1.5, 2.55))
        goods = VGroup(crate(0.7), coin(0.8), chip(0.95)).arrange(RIGHT, buff=0.3).move_to(P(L["cx"] - 1.55, 2.45))
        self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(world), FadeIn(wl), FadeIn(mkt), FadeIn(ml),
                  FadeIn(wall), FadeIn(rog), FadeIn(goods), run_time=c.t(0.12))
        self.hdr = head
        rows = wall.rows
        t_open = self.at(c, "ገበያውም")
        per = max(0.25, min(0.45, (t_open - c.elapsed - 0.1) / 3))
        for rs, to in ((rows[3:], 20), (rows[1:3], 5), (rows[:1], 0)):
            self.sfx("thud", -16)
            self.frozen(rog, *[r.animate.shift(DOWN * 0.5).set_opacity(0) for r in rs], T.animate.set_value(to),
                        run_time=per)
            self.remove(*rs)
        self.until_at(c, "ገበያውም", 0.1)
        self.sfx("whoosh", -12)
        self.frozen(rog, goods.animate.arrange(RIGHT, buff=0.25).scale(0.8).next_to(mkt, UP, buff=0.2),
                    ro.animate.set_color(C_GOODS), run_time=0.7)
        op = am("ገበያው ክፍት · open", 30, color=C_GOODS, weight=BOLD).move_to(P(L["cx"], 0.75))
        self.sfx("ding", -12)
        self.play(FadeIn(op, scale=1.2), run_time=0.35)
        self.play(Circumscribe(op, color=C_GOODS, buff=0.08), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        r1 = row_of([lat("Globalization", 34, color=C_GLOB, weight=BOLD), lat("→", 34, weight=BOLD),
                     brick_wall(2, 3, 0.2, 0.13), lat("↓", 34, color=C_GOODS, weight=BOLD)], 34, buff=0.2)
        r2 = row_of([("እንቅፋትን ያነሳል", INK)], 34)
        r3 = row_of([factory(0.4), lat("→", 30, color=C_FDI, weight=BOLD), village(0.45),
                     ("ታዳጊ አገሮች", C_DEV)], 28, buff=0.18)
        g = self.card("አስታውሱ", [r1, r2, r3])
        box, content = g
        for m in content[1:]:
            m.set_opacity(0)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        self.until_at(c, "ግሎባላይዜሽን", 0.15)
        self.sfx("pop", -12)
        self.play(content[1].animate.set_opacity(1), content[2].animate.set_opacity(1), run_time=0.45)
        self.play(content[3].animate.set_opacity(1), run_time=0.4)
        self.play(Circumscribe(content[1], color=C_ACC, buff=0.08), run_time=max(FPS, min(0.8, c.left(0.6))))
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
        for k in "ABCD":
            with self.cue("opt" + k) as c:
                self.beat_opt(c, k)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("fdi") as c:
            self.clear(c.t(0.04))
            self.beat_fdi(c)
        with self.cue("park") as c:
            self.clear(c.t(0.04))
            self.beat_park(c)
        with self.cue("define") as c:
            self.clear(c.t(0.04))
            self.beat_define(c)
        with self.cue("tariff") as c:
            self.clear(c.t(0.04))
            self.beat_tariff(c)
        with self.cue("liberal") as c:
            self.beat_liberal(c)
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
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 11, "የንግድ ሚዛን መዛባት (trade imbalance)")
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
        with self.cue("tt_wall") as c:
            self.clear(c.t(0.04))
            self.beat_tt_wall(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            reset_card(self)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_tip") as c:
            self.clear(c.t(0.08))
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
