"""2017 E.C. Biology · Question 10 — if the body cannot make enough red blood cells, which mineral-rich food can
correct the problem? Answer A: iron-rich food.

Biology: red blood cells are packed with haemoglobin (about 270 million molecules per cell), the protein that carries
oxygen. One haemoglobin has 4 haem groups, and the centre of each haem is an iron ion (Fe²⁺) that holds one O₂. With
too little iron the body cannot make enough haemoglobin, so fewer, smaller and paler red cells are made:
iron-deficiency anaemia. Iron-rich foods (liver, red meat, lentils, beans, teff, spinach) refill the iron and fix it.
Calcium (the trap: red cells are made in the bone marrow) builds bones and teeth; iodine makes thyroid hormone;
sodium keeps fluid balance and nerve impulses.

What the animation shows:
    * hook: a blood vessel with red cells flowing; the cells thin out and pale (live RBC %), then "Fe or Ca ?" in two
      identical tiles (neither singled out).
    * question card; each option row carries its element tile (Fe · Ca · I · Na).
    * trap: option B with a chip "bone marrow ⇒ Ca ?".
    * rbc: a lens on one red cell in the vessel zooms into a big cell; haemoglobin dots fill it, O₂ pairs bind.
    * heme: the cell shrinks to a corner; one haemoglobin molecule: 4 subunits, 4 haem rings (live counter), an
      orange Fe²⁺ in each centre, 4 O₂ fly in and bind (live O₂ counter).
    * anemia: Fe and Hb meters drop with live %, the field of red cells shrinks, pales and thins; chain
      Fe ↓ → hemoglobin ↓ → RBC ↓, chip "የደም ማነስ = anaemia".
    * foods: liver, red meat, lentils, beans, teff, spinach pop in; an iron spark flies from each into the Fe meter, the
      cells recover and the chain arrows flip to ↑.
    * answer A, why B / C / D fail (bone · thyroid · fluid icons), exam tip (mineral → job grid), recap, next Q11.
Colour code: red cells → crimson (pale pink when anaemic) · iron / Fe → orange · haemoglobin → pink/magenta ·
oxygen → sky blue · calcium → bone beige · iodine → violet · sodium → teal.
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
SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]

C_RBC = "#E11D48"     # red blood cells
C_RBC_D = "#881337"
C_PALE = "#F5C2CC"    # anaemic, pale cells
C_FE = "#FB923C"      # iron
C_O2 = "#38BDF8"      # oxygen
C_HB = "#F472B6"      # haemoglobin
C_HB2 = "#C026D3"
C_HEME = "#FDA4AF"    # haem ring
C_CA = "#E7D7B1"      # calcium / bone
C_I = "#C084FC"       # iodine / thyroid
C_NA = "#2DD4BF"      # sodium / fluid
FPS = 1 / 30
ELEM = {"A": ("Fe", C_FE), "B": ("Ca", C_CA), "C": ("I", C_I), "D": ("Na", C_NA)}

_vs.SUB_COLOURS += [(r"(?i)\biron\b|\bFe(²⁺)?\b", C_FE), (r"(?i)hemoglobin|heme", C_HB),
                    (r"(?i)oxygen|O₂", C_O2), (r"(?i)red blood cells?", C_RBC), (r"(?i)\bcalcium\b", C_CA),
                    (r"(?i)\biodine\b", C_I), (r"(?i)\bsodium\b", C_NA)]


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def phrase_onsets(path, gap=0.22, margin=2.5):
    """Phrase starts for this episode's narration. The kit's fixed -38 dB gate finds only the first onset here (the
    voice files sit on a ~-25 dB floor), so the gate is set relative to the file's own floor."""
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


# ---------------------------------------------------------------------------------------------------- drawings
def rbc_disc(w=0.7, col=C_RBC, op=1.0, tilt=0.0):
    """a red blood cell seen from the side-ish: a disc with a darker dimple (biconcave)."""
    outer = Ellipse(width=w, height=w * 0.62, fill_color=col, fill_opacity=op, stroke_color=C_RBC_D,
                    stroke_width=2, stroke_opacity=op)
    inner = Ellipse(width=w * 0.5, height=w * 0.25, fill_color=interpolate_color(ManimColor(col), ManimColor(C_RBC_D),
                                                                                 0.55),
                    fill_opacity=op, stroke_width=0)
    return VGroup(outer, inner).rotate(tilt)


def el_tile(sym, col, s=0.62, fill=C_PANEL, text_col=None):
    sq = RoundedRectangle(corner_radius=0.12 * s, width=s, height=s, fill_color=fill, fill_opacity=1,
                          stroke_color=col, stroke_width=3)
    t = Text(sym, font=LAT_FONT, font_size=46 * s, color=text_col or col, weight=BOLD).move_to(sq)
    return VGroup(sq, t)


def bone_icon(h=0.4, col=C_CA):
    w = h * 2.4
    shaft = Rectangle(width=w * 0.72, height=h * 0.36, fill_color=col, fill_opacity=1, stroke_width=0)
    knobs = VGroup(*[Circle(radius=h * 0.23, fill_color=col, fill_opacity=1, stroke_width=0).move_to(
        [sx * w * 0.37, sy * h * 0.19, 0]) for sx in (-1, 1) for sy in (-1, 1)])
    return VGroup(shaft, knobs)


def thyroid_icon(h=0.4, col=C_I):
    l = Ellipse(width=h * 0.62, height=h, fill_color=col, fill_opacity=1, stroke_width=0).rotate(0.35).shift(LEFT * h * 0.36)
    r = Ellipse(width=h * 0.62, height=h, fill_color=col, fill_opacity=1, stroke_width=0).rotate(-0.35).shift(RIGHT * h * 0.36)
    mid = Rectangle(width=h * 0.5, height=h * 0.22, fill_color=col, fill_opacity=1, stroke_width=0).shift(DOWN * h * 0.15)
    return VGroup(l, r, mid)


def drop_icon(h=0.4, col=C_NA):
    r = h * 0.34
    pts = [np.array([r * np.sin(t) * (np.sin(t / 2) ** 0.9), -r * np.cos(t) * 1.45, 0])
           for t in np.linspace(0, TAU, 60, endpoint=False)]
    return Polygon(*pts, fill_color=col, fill_opacity=1, stroke_width=0).rotate(PI).scale_to_fit_height(h)


def blob(R, seed, col, op=0.5):
    rng = np.random.default_rng(seed)
    a, b = rng.uniform(0, TAU, 2)
    pts = []
    for t in np.linspace(0, TAU, 64, endpoint=False):
        rr = R * (1 + 0.06 * np.sin(3 * t + a) + 0.04 * np.cos(5 * t + b))
        pts.append([rr * np.cos(t), rr * np.sin(t), 0])
    return Polygon(*pts, fill_color=col, fill_opacity=op, stroke_color=col, stroke_width=3)


def hemoglobin(R=0.95):
    """4 subunits (2 shades), a haem ring near each, an iron in each ring's centre; .slots = where each O₂ binds."""
    subs, hemes, fes, slots = VGroup(), VGroup(), VGroup(), []
    for k, (sx, sy) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1))):
        col = C_HB if k in (0, 3) else C_HB2
        c = np.array([sx * 0.8 * R, sy * 0.7 * R, 0])
        subs.add(blob(R, k + 3, col).move_to(c))
        hc = c + np.array([sx * 0.25 * R, sy * 0.2 * R, 0])
        ring = Square(side_length=0.5 * R, stroke_color=C_HEME, stroke_width=4, fill_color=BG,
                      fill_opacity=0.55).rotate(PI / 4).move_to(hc)
        ns = VGroup(*[Dot(hc + 0.2 * R * v, radius=0.045 * R, color=C_HEME) for v in (UP, DOWN, LEFT, RIGHT)])
        hemes.add(VGroup(ring, ns))
        fes.add(Circle(radius=0.15 * R, fill_color=C_FE, fill_opacity=1, stroke_color=WHITE, stroke_width=2).move_to(hc))
        slots.append(np.array([sx * 0.42 * R, sy * 0.36 * R, 0]))   # O₂ binding spot, relative to its Fe
    g = VGroup(subs, hemes, fes)
    g.subs, g.hemes, g.fes, g.slot_off = subs, hemes, fes, slots
    g.slots = lambda: [f.get_center() + o for f, o in zip(fes, slots)]
    return g


def o2_pair(r=0.1):
    a = Circle(radius=r, fill_color=C_O2, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5)
    b = a.copy().shift(RIGHT * r * 1.5)
    return VGroup(a, b).center()


def bowl(w=0.9, col="#78350F"):
    pts = [[w / 2 * np.cos(t), w * 0.36 * np.sin(t), 0] for t in np.linspace(PI, TAU, 30)]
    return Polygon(*pts, fill_color=col, fill_opacity=1, stroke_color="#A16207", stroke_width=2)


def food_icon(kind, h=0.8):
    rng = np.random.default_rng(len(kind) * 7)
    if kind == "liver":
        a = Ellipse(width=1.0, height=0.55, fill_color="#7F1D1D", fill_opacity=1, stroke_color="#450A0A",
                    stroke_width=3).rotate(0.15)
        b = Ellipse(width=0.62, height=0.4, fill_color="#991B1B", fill_opacity=1, stroke_color="#450A0A",
                    stroke_width=3).shift(RIGHT * 0.32 + DOWN * 0.12).rotate(-0.3)
        g = VGroup(a, b)
    elif kind == "meat":
        s = Ellipse(width=1.0, height=0.66, fill_color="#DC2626", fill_opacity=1, stroke_color="#FDE7E7", stroke_width=6)
        fat = Arc(radius=0.3, start_angle=0.3, angle=2.2, color="#FDE7E7", stroke_width=5).shift(LEFT * 0.1 + DOWN * 0.05)
        bone = Circle(radius=0.08, fill_color=WHITE, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.22 + UP * 0.08)
        g = VGroup(s, fat, bone)
    elif kind in ("lentils", "beans"):
        b = bowl()
        seeds = VGroup()
        for _ in range(13 if kind == "lentils" else 7):
            x, y = rng.uniform(-0.33, 0.33), rng.uniform(0.0, 0.16)
            if kind == "lentils":
                seeds.add(Circle(radius=0.06, fill_color="#EA580C", fill_opacity=1, stroke_color="#7C2D12",
                                 stroke_width=1).move_to([x, y, 0]))
            else:
                seeds.add(Ellipse(width=0.2, height=0.12, fill_color="#9A3412", fill_opacity=1, stroke_color="#FED7AA",
                                  stroke_width=1).rotate(rng.uniform(-0.6, 0.6)).move_to([x, y + 0.02, 0]))
        g = VGroup(seeds, b)
    elif kind == "teff":
        d = Circle(radius=0.48, fill_color="#C8B08A", fill_opacity=1, stroke_color="#8B6F47", stroke_width=3)
        holes = VGroup(*[Dot([rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 0], radius=0.025, color="#8B6F47")
                         for _ in range(22)])
        g = VGroup(d, holes)
    else:  # spinach (kosta)
        leaf = Ellipse(width=0.5, height=0.95, fill_color="#16A34A", fill_opacity=1, stroke_color="#14532D",
                       stroke_width=3)
        rib = Line(DOWN * 0.45, UP * 0.4, color="#86EFAC", stroke_width=3)
        stem = Line(DOWN * 0.45, DOWN * 0.62, color="#14532D", stroke_width=5)
        g = VGroup(leaf, rib, stem).rotate(-0.5)
    return g.scale_to_fit_height(h) if g.height > g.width else g.scale_to_fit_width(h * 1.15)


FOODS = [("liver", "ጉበት", "ጉበት"), ("meat", "ቀይ ስጋ", "ቀይ ስጋ"), ("lentils", "ምስር", "ምስር"),
         ("beans", "ባቄላ", "ባቄላ"), ("teff", "ጤፍ", "ጤፍና"), ("spinach", "ቆስጣ", "ቆስጣ")]


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q10"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing: onsets relative to the file's floor
    def _ons(self, cid):
        cache = self.__dict__.setdefault("_ons_cache", {})
        if cid not in cache:
            info = self.durs.get(cid)
            cache[cid] = phrase_onsets(self.EPISODE / "audio" / info["file"]) if info else []
        return cache[cid]

    @contextmanager
    def cue(self, cid, subtitle=True):
        with super().cue(cid, subtitle) as c:
            if cid in ("pause", "tt_pause", "recap"):   # beats that step on c.onsets (3-2-1, recap ticks)
                o = self._ons(cid)
                if len(o) >= 3:
                    c.onsets = o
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

    # ------------------------------------------------------------------ question card + element tiles
    def build_question(self, q, highlight=()):
        card = super().build_question(q, ())
        s = 0.52 if PORTRAIT else 0.56
        for letter, row in zip("ABCD", self.opts):
            sym, col = ELEM[letter]
            t = el_tile(sym, col, s).next_to(row[2], RIGHT, buff=0.35).set_y(row[0].get_y())
            row.add(t)
        self.hl_rbc = self.words("red blood cells", C_RBC)
        self.hl_min = self.words("mineral-rich", INK)
        return card

    def words(self, phrase, col):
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
        for g in out:
            g.set_color(col)
        return out

    def boxes(self, grp, col):
        return VGroup(*[SurroundingRectangle(g, color=col, buff=0.06, corner_radius=0.06) for g in grp])

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ blood vessel with flowing cells
    def vessel(self, x0, x1, y, h):
        band = Rectangle(width=x1 - x0, height=h, fill_color="#2A0A12", fill_opacity=1, stroke_width=0
                         ).move_to([(x0 + x1) / 2, y, 0])
        top = Line([x0, y + h / 2, 0], [x1, y + h / 2, 0], color="#BE123C", stroke_width=6)
        bot = Line([x0, y - h / 2, 0], [x1, y - h / 2, 0], color="#BE123C", stroke_width=6)
        return VGroup(band, top, bot)

    def flow(self, x0, x1, y, h, n, health=None, w=0.62, speed=1.1, seed=1):
        rng = np.random.default_rng(seed)
        par = [(rng.uniform(0, 1), rng.uniform(-0.28, 0.28) * h, rng.uniform(0, TAU), rng.uniform(0.85, 1.15),
                rng.uniform(-0.5, 0.5)) for _ in range(n)]
        par.sort(key=lambda p: p[0])
        order = rng.permutation(n)
        cells = VGroup(*[rbc_disc(w, tilt=p[4]) for p in par])
        widths = [cl.width for cl in cells]
        st = dict(t=0.0)
        span = x1 - x0

        def upd(g, dt):
            st["t"] += dt
            hv = health.get_value() if health is not None else 1.0
            keep = 0.3 + 0.7 * hv
            col = interpolate_color(ManimColor(C_PALE), ManimColor(C_RBC), hv)
            dim_c = interpolate_color(ManimColor(col), ManimColor(C_RBC_D), 0.55)
            for j, (cell, (ph, dy, wph, sp, tl)) in enumerate(zip(g, par)):
                u = (ph + speed * sp * st["t"] / span) % 1.0
                cell.set_width(widths[j] * (0.72 + 0.28 * hv))
                cell.move_to([x0 + 0.35 + (span - 0.7) * u, y + dy + 0.05 * np.sin(2 * st["t"] + wph), 0])
                vis = float(np.clip(((keep - order[j] / n) * n - 0.3) / 0.4, 0, 1)) * float(
                    np.clip(min(u, 1 - u) / 0.07, 0, 1))
                cell[0].set_fill(col, opacity=vis).set_stroke(opacity=vis)
                cell[1].set_fill(dim_c, opacity=vis)
        cells.add_updater(upd)
        upd(cells, 0)
        return cells

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        if PORTRAIT:
            x0, x1, vy, vh, ty = -3.6, 3.0, 2.9, 2.1, -0.55
        else:
            x0, x1, vy, vh, ty = -6.6, 6.6, 1.35, 2.2, -1.45
        ves = self.vessel(x0, x1, vy, vh)
        self.health = ValueTracker(100)
        h01 = ValueTracker(1)
        h01.add_updater(lambda m: m.set_value(self.health.get_value() / 100))
        self.add(h01)
        cells = self.flow(x0, x1, vy, vh, 12 if PORTRAIT else 16, h01, w=0.78 if PORTRAIT else 0.86)
        lab = am("ቀይ የደም ሴሎች", 32 if PORTRAIT else 36, color=C_RBC, weight=BOLD)
        ro = self.readout(r"\mathrm{RBC}", self.health, "%", decimals=0, color=INK, size=40)
        top = VGroup(lab, ro).arrange(RIGHT, buff=0.4).next_to(ves, UP, buff=0.22).set_x(L["cx"])
        self.play(FadeIn(ves), run_time=c.t(0.05))
        self.add(cells)
        self.frozen(ro, FadeIn(top, shift=DOWN * 0.1), run_time=c.t(0.05))
        # the cells thin out and pale while the narrator says "not enough red blood cells"
        self.play(self.health.animate.set_value(32), run_time=max(FPS, self.at(c, "የሚያስፈልገው", early=0.3)
                                                                   - c.elapsed), rate_func=smooth)
        s = 1.6 if PORTRAIT else 1.9
        fe = el_tile("Fe", INK, s, fill=WHITE, text_col=BG)
        ca = el_tile("Ca", INK, s, fill=WHITE, text_col=BG)
        orr = am("ወይስ", 46 if PORTRAIT else 54, weight=BOLD, color=C_ACC)
        q = lat("?", 110, weight=BOLD, color=C_ACC)
        row = VGroup(fe, orr, ca, q).arrange(RIGHT, buff=0.45).move_to([L["cx"], ty, 0])
        fit(row, L["max_w"] - 0.2)
        c.until(self.at(c, "አይረን", early=0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(fe, scale=0.5), run_time=0.35)
        self.play(FadeIn(orr), run_time=0.25)
        c.until(self.at(c, "ካልሲየም", early=0.25))
        self.sfx("pop", -10)
        self.play(FadeIn(ca, scale=0.5), run_time=0.35)
        self.play(FadeIn(q, scale=0.4), run_time=max(FPS, min(0.35, c.left(0.5))))
        self.play(Wiggle(q), run_time=max(FPS, min(0.9, c.left(0.7))))
        self.wait(max(FPS, c.left(0.5)))
        self.remove(h01)

    # ------------------------------------------------------------------ question beats (YouTube)
    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.play(Write(self.q_stem), run_time=c.t(0.62))
        b = self.boxes(self.hl_rbc, C_RBC)
        self.sfx("pop", -12)
        self.play(Create(b), run_time=max(FPS, min(0.45, c.left(0.4))))
        self.play(FadeOut(b), run_time=max(FPS, min(0.3, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))

    def beat_q2(self, c):
        c.until(self.at(c, "የትኛው", early=0.25))
        b = self.boxes(self.hl_min, C_ACC)
        self.sfx("pop", -12)
        self.play(Create(b), run_time=0.4)
        self.play(Wiggle(b), run_time=max(FPS, min(0.8, c.left(0.5))))
        self.play(FadeOut(b), run_time=max(FPS, min(0.3, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.35)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.4)
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.wait(max(FPS, c.left(0.5)))

    def beat_trap(self, c):
        o = self.opts
        self.play(*[o[j].animate.set_opacity(0.4) for j in (0, 2, 3)], o[1][0].animate.set_stroke(C_ACC, width=5),
                  run_time=0.4)
        c.until(self.at(c, "ቀይ የደም", early=0.2))
        self.play(Circumscribe(self.hl_rbc, color=C_RBC, buff=0.05), run_time=max(FPS, min(0.9, c.left(0.4))))
        c.until(self.at(c, "በአጥንት", early=0.25))
        sz = 22 if PORTRAIT else 25
        chip = self.row_chip(1, [bone_icon(0.3), lat("bone marrow", sz, weight=BOLD, color=C_CA),
                                 mtx(r"\Rightarrow", INK, 32), lat("Ca ?", sz + 2, weight=BOLD, color=C_ACC)],
                             color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ታዲያ", early=0.2))
        self.play(Wiggle(o[1][3]), Wiggle(chip[1][-1]), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ inside a red cell
    def beat_rbc(self, c):
        if PORTRAIT:
            x0, x1, vy, vh = -3.6, 3.0, 4.05, 1.1
            lens_p, lens_r = np.array([-1.7, vy, 0]), 0.45
            big_p, big_r = np.array([L["cx"], 0.75, 0]), 2.1
        else:
            x0, x1, vy, vh = -6.6, -0.6, 1.75, 1.45
            lens_p, lens_r = np.array([-3.5, vy, 0]), 0.55
            big_p, big_r = np.array([2.9, 0.5, 0]), 2.3
        ves = self.vessel(x0, x1, vy, vh)
        cells = self.flow(x0, x1, vy, vh, 8 if PORTRAIT else 9, None, w=0.6, speed=0.9, seed=5)
        self.play(FadeIn(ves), run_time=c.t(0.05))
        self.add(cells)
        lens = Circle(radius=lens_r, color=WHITE, stroke_width=4).move_to(lens_p).set_z_index(4)
        big = Circle(radius=big_r, color=WHITE, stroke_width=4, fill_color=C_PANEL, fill_opacity=1).move_to(big_p)
        d = big_p - lens_p
        nrm = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
        l1 = Line(lens_p + nrm * lens_r, big_p + nrm * big_r, color=WHITE, stroke_width=2, stroke_opacity=0.6)
        l2 = Line(lens_p - nrm * lens_r, big_p - nrm * big_r, color=WHITE, stroke_width=2, stroke_opacity=0.6)
        cell = rbc_disc(big_r * 1.55).move_to(big_p)
        cell_lab = am("ቀይ የደም ሴል", 26, color=C_RBC, weight=BOLD)
        if PORTRAIT:
            cell_lab.next_to(ves, UP, buff=0.15).set_x(L["cx"])
        else:
            cell_lab.next_to(ves, UP, buff=0.2)
        self.play(Create(lens), FadeIn(cell_lab, shift=DOWN * 0.1), run_time=0.5)
        self.play(Create(l1), Create(l2), FadeIn(big, scale=0.3), run_time=0.6)
        self.play(GrowFromCenter(cell), run_time=0.5)
        # haemoglobin fills the cell
        rng = np.random.default_rng(4)
        a, b = cell[0].width / 2 * 0.86, cell[0].height / 2 * 0.82
        pts = []
        while len(pts) < 42:
            x, y = rng.uniform(-a, a), rng.uniform(-b, b)
            if (x / a) ** 2 + (y / b) ** 2 < 1:
                pts.append(big_p + np.array([x, y, 0]))
        hbs = VGroup(*[Dot(p, radius=0.075, color=C_HB).set_z_index(3) for p in pts])
        if PORTRAIT:
            hb_lab = VGroup(lat("hemoglobin", 34, weight=BOLD, color=C_HB),
                            am("≈ 270 ሚሊዮን በአንድ ሴል", 26, color=INK)).arrange(DOWN, buff=0.1)
            fit(hb_lab, 6.3).next_to(big, DOWN, buff=0.18).set_x(L["cx"])
        else:
            hb_lab = VGroup(lat("hemoglobin", 34, weight=BOLD, color=C_HB),
                            am("≈ 270 ሚሊዮን በአንድ ሴል", 26, color=INK)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            hb_lab.move_to([-3.6, -0.55, 0])
        c.until(self.at(c, "በሂሞግሎቢን", early=0.25))
        self.sfx("sparkle", -14)
        self.play(LaggedStart(*[GrowFromCenter(h) for h in hbs], lag_ratio=0.04), FadeIn(hb_lab, shift=UP * 0.1),
                  run_time=max(FPS, min(1.6, c.left(0.4))))
        if not PORTRAIT:
            arr = Arrow(hb_lab.get_right() + RIGHT * 0.05, hbs[5].get_center(), buff=0.12, color=C_HB, stroke_width=4,
                        max_tip_length_to_length_ratio=0.12)
            self.play(GrowArrow(arr), run_time=0.4)
        # oxygen comes in and binds
        c.until(self.at(c, "ኦክሲጅንን", early=0.25))
        tgt = [hbs[k].get_center() + np.array([0.1, 0.07, 0]) for k in range(0, 42, 3)]
        src = big_p + (LEFT * (big_r + 0.6) + UP * 0.3 if not PORTRAIT else UP * (big_r + 0.1) + RIGHT * 2.0)
        o2s = VGroup(*[o2_pair(0.055).move_to(src + np.array([0.0, 0.12 * (k % 5) - 0.24, 0])).set_z_index(4)
                       for k in range(len(tgt))])
        o2_lab = lat("O₂", 34, weight=BOLD, color=C_O2).next_to(o2s, LEFT if not PORTRAIT else DOWN, buff=0.15).set_z_index(4)
        self.play(FadeIn(o2s), FadeIn(o2_lab), run_time=0.35)
        self.play(LaggedStart(*[o.animate.move_to(t) for o, t in zip(o2s, tgt)], lag_ratio=0.08),
                  run_time=max(FPS, min(1.8, c.left(0.6))))
        self.play(Indicate(cell[0], color="#FB7185", scale_factor=1.03), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.cellview = VGroup(big, cell, hbs, o2s)
        self.rbc_bits = VGroup(ves, lens, l1, l2, cell_lab, hb_lab, o2_lab)
        self.rbc_flow = cells
        if not PORTRAIT:
            self.rbc_bits.add(arr)

    # ------------------------------------------------------------------ one haemoglobin: 4 haem, 4 Fe, 4 O₂
    def counter(self, label, tracker, col, size):
        lab = lat(label, size, weight=BOLD, color=col)
        ro = self.readout("", tracker, "", decimals=0, color=col, size=size + 6)
        return VGroup(lab, ro).arrange(RIGHT, buff=0.2), ro

    def beat_heme(self, c):
        self.drop(self.rbc_flow, *self.rbc_bits, rt=0.35)
        if PORTRAIT:
            crumb_p, crumb_w = np.array([-2.75, 4.55, 0]), 1.0
            mol_p, R = np.array([L["cx"], 1.55, 0]), 1.0
        else:
            crumb_p, crumb_w = np.array([-5.5, 2.45, 0]), 1.35
            mol_p, R = np.array([0.2, 0.45, 0]), 0.98
        self.play(self.cellview.animate.scale_to_fit_width(crumb_w).move_to(crumb_p), run_time=0.55)
        mol = hemoglobin(R).move_to(mol_p)
        title = lat("hemoglobin", 36 if PORTRAIT else 40, weight=BOLD, color=C_HB).next_to(mol.subs, UP, buff=0.3)
        arr = Arrow(self.cellview.get_right() + DOWN * 0.1, title.get_left() + LEFT * 0.1, buff=0.1, color=DIM,
                    stroke_width=4, max_tip_length_to_length_ratio=0.15)
        if PORTRAIT:
            arr = Arrow(self.cellview.get_right(), title.get_left(), buff=0.12, color=DIM, stroke_width=4,
                        max_tip_length_to_length_ratio=0.2)
        self.play(GrowArrow(arr), LaggedStart(*[GrowFromCenter(s) for s in mol.subs], lag_ratio=0.2),
                  FadeIn(title, shift=DOWN * 0.1), run_time=max(FPS, min(1.0, self.at(c, "አራት", early=0.3) - c.elapsed)))
        # counters
        n_heme, n_o2 = ValueTracker(0), ValueTracker(0)
        sz = 34 if PORTRAIT else 38
        ch, rh = self.counter("heme", n_heme, C_HEME, sz)
        co, ro = self.counter("O₂", n_o2, C_O2, sz)
        if PORTRAIT:
            cnt = VGroup(ch, co).arrange(RIGHT, buff=0.9).move_to([L["cx"], -1.85, 0])
        else:
            cnt = VGroup(ch, co).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([5.0, 0.6, 0])
        c.until(self.at(c, "አራት", early=0.25))
        self.frozen(rh, FadeIn(ch), run_time=0.25)
        rh.resume_updating()
        self.sfx("pop", -12)
        self.play(LaggedStart(*[Create(h[0]) for h in mol.hemes], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(h[1]) for h in mol.hemes], lag_ratio=0.3),
                  n_heme.animate.set_value(4), run_time=max(FPS, min(1.6, c.left(0.4))), rate_func=linear)
        hl = lat("heme", 30, weight=BOLD, color=C_HEME)
        if PORTRAIT:
            hl.move_to([2.3, mol.hemes[1].get_y() + 0.75, 0])
        else:
            hl.move_to([-3.2, mol.hemes[0].get_y() + 0.5, 0])
        ha = Arrow(hl.get_center(), mol.hemes[1 if PORTRAIT else 0].get_center(), buff=0.35, color=C_HEME,
                   stroke_width=4, max_tip_length_to_length_ratio=0.18)
        self.play(FadeIn(hl), GrowArrow(ha), run_time=0.4)
        # iron in the centre of every haem
        c.until(self.at(c, "በእያንዳንዳቸው", early=0.25))
        self.sfx("sparkle", -12)
        self.play(LaggedStart(*[GrowFromCenter(f) for f in mol.fes], lag_ratio=0.2), run_time=0.8)
        self.play(*[Flash(f, color=C_FE, line_length=0.16, num_lines=10, flash_radius=0.2) for f in mol.fes],
                  run_time=0.5)
        fl = VGroup(lat("Fe²⁺", 34, weight=BOLD, color=C_FE), am("(iron)", 24, color=C_FE)).arrange(DOWN, buff=0.06)
        if PORTRAIT:
            fl.move_to([2.3, mol.fes[3].get_y() - 0.55, 0])
            fa_t = mol.fes[3]
        else:
            fl.move_to([-3.2, mol.fes[2].get_y() - 0.4, 0])
            fa_t = mol.fes[2]
        fa = Arrow(fl.get_center(), fa_t.get_center(), buff=0.45, color=C_FE, stroke_width=4,
                   max_tip_length_to_length_ratio=0.18)
        c.until(self.at(c, "አይረን", early=0.3))
        self.play(FadeIn(fl, shift=UP * 0.1), GrowArrow(fa), run_time=0.4)
        # oxygen binds to each iron
        c.until(self.at(c, "ኦክሲጅንን", early=0.25))
        o2s = VGroup()
        slots = mol.slots()
        for k, s in enumerate(slots):
            o = o2_pair(0.1 * R).rotate(0.6 if k in (0, 3) else -0.6)
            far = mol_p + (s - mol_p) * 2.3
            o2s.add(o.move_to(far).set_z_index(5))
        self.frozen(ro, FadeIn(co), FadeIn(o2s), run_time=0.3)
        ro.resume_updating()
        bonds = VGroup(*[Line(f.get_center(), s, color=C_O2, stroke_width=3, buff=f.width / 2) for f, s in zip(mol.fes, slots)])
        bonds.set_z_index(1)
        self.play(LaggedStart(*[o.animate.move_to(s) for o, s in zip(o2s, slots)], lag_ratio=0.25),
                  n_o2.animate.set_value(4), run_time=max(FPS, min(1.4, c.left(0.6))), rate_func=linear)
        self.sfx("ding", -12)
        self.play(Create(bonds), run_time=max(FPS, min(0.4, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ anaemia: iron low → fewer, paler cells
    def cell_field(self, tr, x0, x1, y0, y1, cols=5, rows=3, w=1.0):
        rng = np.random.default_rng(11)
        N = cols * rows
        order = rng.permutation(N)
        centres = []
        for r in range(rows):
            for k in range(cols):
                x = x0 + (x1 - x0) * (k + 0.5 + (0.25 if r % 2 else -0.15)) / (cols + 0.1)
                y = y1 - (y1 - y0) * (r + 0.5) / rows
                centres.append((np.array([x, y, 0]), rng.uniform(-0.35, 0.35)))

        def build():
            v = tr.get_value() / 100
            col = interpolate_color(ManimColor(C_PALE), ManimColor(C_RBC), v)
            g = VGroup()
            for k, (p, tl) in enumerate(centres):
                vis = float(np.clip(((0.35 + 0.65 * v - order[k] / N) * N - 0.3) / 0.4, 0, 1))
                if vis > 0.02:
                    g.add(rbc_disc(w * (0.68 + 0.32 * v), col, vis, tl).move_to(p))
            return g
        return always_redraw(build)

    def meter(self, tr, col, x, y0, y1, w=0.6):
        frame = RoundedRectangle(corner_radius=0.1, width=w, height=y1 - y0, stroke_color=DIM, stroke_width=3,
                                 fill_color=C_PANEL, fill_opacity=1).move_to([x, (y0 + y1) / 2, 0])

        def build():
            h = max(0.02, (y1 - y0 - 0.1) * tr.get_value() / 100)
            return Rectangle(width=w - 0.12, height=h, fill_color=col, fill_opacity=1, stroke_width=0
                             ).move_to([x, y0 + 0.05 + h / 2, 0])
        return frame, always_redraw(build)

    def beat_anemia(self, c):
        self.clear(c.t(0.04))
        self.iron = ValueTracker(100)
        y0, y1 = -0.1, 2.45
        f_fr, f_bar = self.meter(self.iron, C_FE, -5.75, y0, y1)
        h_fr, h_bar = self.meter(self.iron, C_HB, -4.45, y0, y1)
        f_lab = lat("Fe", 30, weight=BOLD, color=C_FE).next_to(f_fr, DOWN, buff=0.15)
        h_lab = lat("Hb", 30, weight=BOLD, color=C_HB).next_to(h_fr, DOWN, buff=0.15)
        f_ro = self.readout("", self.iron, "%", decimals=0, color=C_FE, size=30)
        h_ro = self.readout("", self.iron, "%", decimals=0, color=C_HB, size=30)
        f_ro.next_to(f_fr, UP, buff=0.12).shift(LEFT * 0.25)
        h_ro.next_to(h_fr, UP, buff=0.12).shift(RIGHT * 0.25)
        field = self.cell_field(self.iron, -2.9, 6.2, y0 + 0.05, y1, cols=6, rows=3, w=1.05)
        self.play(FadeIn(VGroup(f_fr, h_fr, f_lab, h_lab)), run_time=0.35)
        self.add(f_bar, h_bar, field)
        self.frozen(f_ro, FadeIn(f_ro), FadeIn(h_ro), run_time=0.3)
        h_ro.resume_updating()

        def link(sym, col, word=None):
            parts = [lat(sym, 30, weight=BOLD, color=col)] if word is None else [am(word, 28, weight=BOLD, color=col)]
            arrow = lat("↓", 34, weight=BOLD, color=C_BAD)
            return VGroup(*parts, arrow).arrange(RIGHT, buff=0.08)
        k1, k2, k3 = link("Fe", C_FE), link("hemoglobin", C_HB), link(None, C_RBC, "ቀይ የደም ሴሎች")
        a1, a2 = mtx(r"\rightarrow", DIM, 40), mtx(r"\rightarrow", DIM, 40)
        chain = VGroup(k1, a1, k2, a2, k3).arrange(RIGHT, buff=0.3).move_to([0.6, 3.15, 0])
        self.chain = chain
        self.sfx("whoosh", -14)
        self.play(FadeIn(k1), self.iron.animate.set_value(70), run_time=max(FPS, min(1.6, c.left(0.3))))
        c.until(self.at(c, "በቂ ሂሞግሎቢን", early=0.3))
        self.play(FadeIn(a1), FadeIn(k2), self.iron.animate.set_value(45), run_time=1.0)
        self.play(FadeIn(a2), FadeIn(k3), self.iron.animate.set_value(25),
                  run_time=max(FPS, min(1.3, self.at(c, "ይህ የደም", early=0.3) - c.elapsed)))
        c.until(self.at(c, "ይህ የደም", early=0.25))
        chip = VGroup(am("የደም ማነስ", 30, weight=BOLD, color=INK), mtx("=", INK, 36),
                      lat("anaemia", 30, weight=BOLD, color=C_PALE)).arrange(RIGHT, buff=0.2)
        box = SurroundingRectangle(chip, buff=0.16, corner_radius=0.12, color=C_BAD, stroke_width=3, fill_color=BG,
                                   fill_opacity=0.95)
        self.anem_chip = VGroup(box, chip).move_to([1.7, -0.75, 0])
        self.sfx("wrong", -16)
        self.play(FadeIn(self.anem_chip, shift=UP * 0.15), run_time=0.45)
        c.until(self.at(c, "አኒሚያ", early=0.25))
        self.play(Circumscribe(chip[2], color=C_BAD), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))
        self.f_fr = f_fr

    def beat_foods(self, c):
        self.drop(self.anem_chip, rt=0.25)
        xs = np.linspace(-5.4, 5.4, 6)
        items = VGroup()
        for (kind, name, _), x in zip(FOODS, xs):
            ic = food_icon(kind, 0.85)
            lab = am(name, 26, weight=BOLD, color=INK)
            items.add(VGroup(ic, lab).arrange(DOWN, buff=0.12).move_to([x, -1.55, 0]))
        lab = VGroup(lat("Fe", 28, weight=BOLD, color=C_FE), am("የበዛባቸው ምግቦች", 26, weight=BOLD, color=C_FE)
                     ).arrange(RIGHT, buff=0.15).move_to([1.6, -0.7, 0])
        self.play(FadeIn(lab, shift=UP * 0.1), run_time=0.3)
        target = self.f_fr.get_bottom() + UP * 0.4
        for k, ((kind, name, mk), it) in enumerate(zip(FOODS, items)):
            c.until(self.at(c, mk, early=0.2))
            self.sfx("pop", -14)
            spark = Dot(it[0].get_center(), radius=0.09, color=C_FE).set_z_index(10)
            self.play(FadeIn(it, scale=0.6, shift=UP * 0.15), run_time=0.3)
            self.add(spark)
            self.play(spark.animate.move_to(target), self.iron.animate.set_value(25 + 75 * (k + 1) / 6),
                      run_time=0.35, rate_func=rush_into)
            self.remove(spark)
        # the chain recovers: ↓ becomes ↑
        ups = [lat("↑", 34, weight=BOLD, color=C_GOOD).move_to(k[-1]) for k in (self.chain[0], self.chain[2],
                                                                                 self.chain[4])]
        self.sfx("ding", -12)
        self.play(*[Transform(k[-1], u) for k, u in zip((self.chain[0], self.chain[2], self.chain[4]), ups)],
                  run_time=max(FPS, min(0.6, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ why the others fail
    def beat_why(self, c):
        o = self.opts
        tag = getattr(self, "answer_tag", None)
        if tag is not None:
            box = o[self.answer_k][0]
            if not (tag.get_top()[1] <= box.get_top()[1] + 0.01 and tag.get_bottom()[1] >= box.get_bottom()[1] - 0.01):
                self.play(FadeOut(tag), run_time=0.2)
        sz = 22 if PORTRAIT else 24
        chips = {
            1: self.row_chip(1, [bone_icon(0.26), am("አጥንት · ጥርስ · blood clotting", sz)], color=C_BAD),
            2: self.row_chip(2, [thyroid_icon(0.34), am("thyroid hormone · goitre", sz)], color=C_BAD),
            3: self.row_chip(3, [drop_icon(0.34), am("የፈሳሽ ሚዛን · nerves", sz)], color=C_BAD),
        }
        for i, mk in ((1, "ካልሲየም"), (2, "አዮዲን"), (3, "ሶዲየም")):
            c.until(self.at(c, mk, early=0.2))
            self.sfx("pop", -14)
            self.play(o[i].animate.set_opacity(1), FadeIn(chips[i], shift=LEFT * 0.2), run_time=0.45)
        self.play(Indicate(o[self.answer_k][0], color=C_ACC, scale_factor=1), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))

    # ------------------------------------------------------------------ tip cards
    def job_rows(self):
        sz = 30

        def pair(sym, col, icon, text):
            return VGroup(el_tile(sym, col, 0.62), mtx(r"\rightarrow", INK, 38), icon, am(text, sz, weight=BOLD, color=col)
                          ).arrange(RIGHT, buff=0.2)
        p = [pair("Fe", C_FE, rbc_disc(0.6), "ደም · hemoglobin"),
             pair("Ca", C_CA, bone_icon(0.32), "አጥንት · ጥርስ"),
             pair("I", C_I, thyroid_icon(0.42), "thyroid"),
             pair("Na", C_NA, drop_icon(0.42), "ፈሳሽ · nerves")]
        grid = VGroup(*p).arrange_in_grid(2, 2, buff=(0.7, 0.35), col_alignments="ll")
        return grid

    def beat_tip(self, c):
        grid = self.job_rows()
        head2 = am("ማዕድኑን ከሥራው ጋር አጣምሩ", 32, color=INK)
        g = self.card("የፈተና ምክር", [head2, grid])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.12))
        c.until(self.at(c, "ከሥራው", early=0.6))
        self.play(FadeIn(content[1], shift=UP * 0.1), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in grid], lag_ratio=0.25),
                  run_time=max(FPS, min(1.4, self.at(c, "አይረን ለደም", early=0.3) - c.elapsed - 0.1)))
        for k, mk, col in ((0, "አይረን ለደም", C_FE), (1, "ካልሲየም ለአጥንት", C_CA)):
            c.until(self.at(c, mk, early=0.25))
            b = SurroundingRectangle(grid[k], color=col, buff=0.12, corner_radius=0.1, stroke_width=4)
            self.play(Create(b), run_time=max(FPS, min(0.5, c.left(0.5))))
        self.wait(max(FPS, c.left(0.5)))

    def beat_tt_tip(self, c):
        mini = hemoglobin(0.26)
        chain = VGroup(el_tile("Fe", C_FE, 0.7), mtx(r"\rightarrow", INK, 40), mini, mtx(r"\rightarrow", INK, 40),
                       rbc_disc(0.8)).arrange(RIGHT, buff=0.3)
        names = VGroup(lat("iron", 24, color=C_FE), lat("hemoglobin", 24, color=C_HB),
                       am("ቀይ የደም ሴል", 22, color=C_RBC))
        for n, m in zip(names, (chain[0], chain[2], chain[4])):
            n.next_to(m, DOWN, buff=0.15)
        line = VGroup(am("Fe ከሌለ", 32, weight=BOLD, color=C_FE), mtx(r"\rightarrow", INK, 40),
                      am("በቂ hemoglobin የለም", 32, weight=BOLD, color=C_HB)).arrange(RIGHT, buff=0.2)
        g = self.card("አስታውሱ", [VGroup(chain, names), line])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), FadeIn(content[1]), run_time=c.t(0.2))
        c.until(self.at(c, "አይረን ከሌለ", early=0.25))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=max(FPS, min(0.6, c.left(0.5))))
        self.play(Circumscribe(content[2], color=C_FE), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.wait(max(FPS, c.left(0.5)))


VERDICT = {"A": True, "B": False, "C": False, "D": False}
RECAP = ["ቀይ የደም ሴል → hemoglobin", "hemoglobin → iron (Fe)", "መልሱ A · Iron-rich food"]


# =============================================================== YouTube 16:9
class YouTube(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q)
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("q2") as c:
            self.beat_q2(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("rbc") as c:
            self.clear(c.t(0.05))
            self.beat_rbc(c)
        with self.cue("heme") as c:
            self.beat_heme(c)
        with self.cue("anemia") as c:
            self.beat_anemia(c)
        with self.cue("foods") as c:
            self.beat_foods(c)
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
            self.beat_next(c, 11, "scientific names እንዴት ይጻፋሉ?")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q)
        with self.cue("tt_q") as c:
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.34))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.05))
            b = self.boxes(self.hl_rbc, C_RBC)
            self.play(Create(b), run_time=max(FPS, min(0.5, c.left(0.5))))
            self.wait(max(FPS, c.left(0.5)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("rbc") as c:
            self.clear(c.t(0.05))
            self.beat_rbc(c)
        with self.cue("heme") as c:
            self.beat_heme(c)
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
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
