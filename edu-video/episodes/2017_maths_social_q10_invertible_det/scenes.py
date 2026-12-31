"""2017 E.C. Maths (Social) · Question 10 — for which x is [[1, 0, 1], [2x+1, 3, 0], [1, −1, x]] invertible?
det = 1·(3x − 0) − 0·(…) + 1·((2x+1)(−1) − 3·1) = 3x − 2x − 4 = x − 4, so invertible exactly when x ≠ 4 (answer B).

What the animation shows:
    * hook: the 3×3 matrix as a grid of tiles (both x entries yellow), "A⁻¹ = ?" and four equal tiles
      x ≠ −1 · x ≠ 4 · x ≠ 0 · x ≠ 3 (none singled out).
    * trap (C): a red arrow down the main diagonal, 1·3·x = 3x ⇒ x ≠ 0 ?, then the non-zero entries below the
      diagonal light up: the matrix is not triangular, so the diagonal product is not the determinant.
    * inv: a parallelogram spanned by two arrows with a live det readout; it is squashed flat (det → 0) and the
      rule appears: det ≠ 0 ⇒ A⁻¹ ✓, det = 0 ⇒ A⁻¹ ✗.
    * row1: row 1 boxed (magenta) with its + − + signs; the sum line det A = 1·M₁₁ − 0·M₁₂ + 1·M₁₃ is written and the
      0-term is struck out.
    * t1: red lasers cross out row 1 / column 1; the four left-over tiles fly into a blue 2×2 block M₁₁ with
      determinant bars; diagonal arrows give 3·x − 0·(−1) = 3x, which flies into the sum line.
    * t3: same for column 3 (orange block M₁₃): (2x+1)(−1) − 3·1 = −2x − 4 → into the sum line.
    * det: 3x − 2x = x and −4 → det A = x − 4 (teal box).
    * zero: the graph of det = x − 4; a point slides along it with live x / det readouts and hits 0 only at x = 4
      (red ring, A⁻¹ ✗) → x ≠ 4.
    * check: x = 4 is put into the tiles (2x+1 → 9, x → 4): 12 − 12 = 0 ✓.
    * answer B, why A / C / D fail (det at −1, 0, 3 is −5, −4, −1: all non-zero), exam tip, recap, next: Question 11.
Colour code: x → yellow · expansion row 1 and its signs → magenta · M₁₁ term → blue · M₁₃ term → orange ·
subtracted diagonal products → pink · determinant → teal · crossed out / singular / trap → red.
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

C_X = C_ACC          # the variable x -> yellow
C_ROW = "#E879F9"    # expansion row 1 and its + − + signs -> magenta
C_T1 = "#38BDF8"     # first term / minor M11 -> blue
C_T3 = "#FB923C"     # third term / minor M13 -> orange
C_SUB = "#F472B6"    # the subtracted (anti-diagonal) product -> pink
C_DET = "#2DD4BF"    # the determinant -> teal
FPS = 1 / 30

VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["det = x − 4",
         "x = 4 → det = 0 → inverse የለም",
         "x ≠ 4 → መልሱ B"]
RECAP_MARKS = ("ዲተርሚናንቱ", "ኤክስ አራት መሆን", "መልሱ")

_vs.SUB_COLOURS += [(r"\bdet\b|x − 4", C_DET), (r"\brow 1\b", C_ROW)]

# entries as (tex, colour) parts; x stays yellow everywhere
ENT = [[[("1", INK)], [("0", INK)], [("1", INK)]],
       [[("2", INK), ("x", C_X), ("+1", INK)], [("3", INK)], [("0", INK)]],
       [[("1", INK)], [("-1", INK)], [("x", C_X)]]]
X_TILES = [(1, 0), (2, 2)]

if PORTRAIT:
    G = dict(gc=(L["cx"], 3.15), tw=1.25, th=0.82, px=1.42, py=0.96, ts=40, head=(L["cx"], 4.65), hs=40)
else:
    G = dict(gc=(-4.4, 0.6), tw=1.2, th=0.85, px=1.32, py=0.98, ts=40, head=(0.0, 3.2), hs=44,
             mc=(2.0, 1.15), rx=2.6, fy=-0.45, sy=-2.2)


def mtx(s, color=INK, size=40):
    return MathTex(s, font_size=size, color=color)


def ptex(parts, size):
    """MathTex from [(tex, color), ...]."""
    m = MathTex(*[t for t, _ in parts], font_size=size)
    for sub, (_, col) in zip(m, parts):
        sub.set_color(col)
    return m


def colored(tex_parts, colors, size):
    m = MathTex(*tex_parts, font_size=size, color=INK)
    for i, col in colors.items():
        m[i].set_color(col)
    return m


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


def parens(h, w, color=INK):
    """matrix parentheses around a block of height h and width w (centered at the origin)."""
    top, bot = UP * h / 2, DOWN * h / 2
    lft = ArcBetweenPoints(LEFT * w / 2 + top, LEFT * w / 2 + bot, angle=PI / 3.2, color=color, stroke_width=4)
    rgt = ArcBetweenPoints(RIGHT * w / 2 + top, RIGHT * w / 2 + bot, angle=-PI / 3.2, color=color, stroke_width=4)
    return VGroup(lft, rgt)


def laser(length, vertical=False):
    core = Rectangle(width=length, height=0.1, stroke_width=0, fill_color=C_BAD, fill_opacity=0.95)
    glow = Rectangle(width=length + 0.1, height=0.3, stroke_width=0, fill_color=C_BAD, fill_opacity=0.22)
    g = VGroup(glow, core).set_z_index(9)
    return g.rotate(PI / 2) if vertical else g


class Grid:
    """the 3×3 matrix as tiles + parentheses (not a mobject: holds the parts)."""

    def __init__(self, center, ent=ENT):
        self.c = np.array([center[0], center[1], 0.0])
        self.tiles = [[self.tile(ent[i][j]).move_to(self.pos(i, j)) for j in range(3)] for i in range(3)]
        h, w = 2 * G["py"] + G["th"], 2 * G["px"] + G["tw"]
        self.par = parens(h + 0.25, w + 0.3).move_to(self.c)
        self.flat = [self.tiles[i][j] for i in range(3) for j in range(3)]
        self.all = VGroup(*self.flat, self.par)

    def pos(self, i, j):
        return self.c + np.array([(j - 1) * G["px"], (1 - i) * G["py"], 0.0])

    @staticmethod
    def tile(parts):
        box = RoundedRectangle(corner_radius=0.12, width=G["tw"], height=G["th"], stroke_color=DIM, stroke_width=2.5,
                               fill_color=C_CARD, fill_opacity=1)
        t = ptex(parts, G["ts"]).move_to(box).set_z_index(5)
        return VGroup(box, t)


class Q10(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Maths (Social) · Q10"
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

    def tail(self, c):
        self.wait(max(FPS, c.left(0.5)))

    def until_at(self, c, marker, lead=0.0):
        c.until(self.at(c, marker) - lead)

    # ------------------------------------------------------------------ helpers
    def header(self, mob, rt=0.4):
        mob.move_to([G["head"][0], G["head"][1], 0])
        fit(mob, L["max_w"] - 0.4)
        old = getattr(self, "hdr", None)
        if old is not None and old in self.mobjects:
            self.play(FadeOut(old, shift=UP * 0.2), FadeIn(mob, shift=UP * 0.2), run_time=rt)
            self.remove(old)
        else:
            self.play(FadeIn(mob, shift=DOWN * 0.2), run_time=rt)
        self.hdr = mob

    def show_grid(self, g, rt):
        self.play(Create(g.par), LaggedStart(*[FadeIn(t, scale=0.6) for t in g.flat], lag_ratio=0.1), run_time=rt)

    def row_marks(self, g):
        box = SurroundingRectangle(VGroup(*g.tiles[0]), color=C_ROW, buff=0.08, corner_radius=0.12, stroke_width=5)
        signs = VGroup(*[mtx(s, C_ROW, 46).move_to(g.pos(0, j) + UP * (G["th"] / 2 + 0.36))
                         for j, s in enumerate(("+", "-", "+"))])
        return box, signs

    def morph(self, old, new, pairs, rt=0.7, sources=None, extra_out=()):
        """old/new: MathTex with several parts. pairs: (i_old, i_new) parts that move; other old parts fade out;
        new parts listed in `sources` grow from a copy of that mobject; the rest fade in."""
        sources = sources or {}
        used_o, used_n = {a for a, _ in pairs}, {b for _, b in pairs}
        anims = [ReplacementTransform(old[a], new[b]) for a, b in pairs]
        anims += [FadeOut(old[i]) for i in range(len(old)) if i not in used_o]
        anims += [FadeOut(m) for m in extra_out]
        for j in range(len(new)):
            if j in used_n:
                continue
            anims.append(TransformFromCopy(sources[j], new[j]) if j in sources else FadeIn(new[j], shift=UP * 0.15))
        self.play(*anims, run_time=rt)
        self.remove(old, *extra_out)
        for m in new:
            self.remove(m)
        self.add(new)
        return new

    def cross(self, g, col, rt=0.35):
        """red lasers through row 1 and column `col`; the crossed tiles dim."""
        lr = laser(2 * G["px"] + G["tw"] + 0.35).move_to(g.pos(0, 1))
        lc = laser(2 * G["py"] + G["th"] + 0.35, vertical=True).move_to(g.pos(1, col))
        crossed = [(0, j) for j in range(3)] + [(i, col) for i in (1, 2)]
        self.sfx("whoosh", -12)
        self.play(FadeIn(lr, shift=RIGHT * 1.5), run_time=rt)
        self.play(FadeIn(lc, shift=DOWN * 1.5), *[g.tiles[i][j].animate.set_opacity(0.25) for i, j in crossed],
                  run_time=rt)
        self.lasers = VGroup(lr, lc)

    def minor_block(self, g, keep, color, name, rt=0.7):
        """the four tiles left over fly into a 2×2 block with determinant bars."""
        bc = np.array([G["mc"][0] + 0.75, G["mc"][1], 0.0])
        copies, anims = {}, []
        for n, (i, j) in enumerate(keep):
            ii, jj = divmod(n, 2)
            cp = g.tiles[i][j].copy().set_z_index(5)
            tgt = cp.copy().set_opacity(1)
            tgt[0].set_stroke(color, width=4)
            tgt.move_to(bc + np.array([(jj - 0.5) * G["px"], (0.5 - ii) * G["py"], 0.0]))
            anims.append(Transform(cp, tgt, path_arc=-PI / 5))
            copies[(ii, jj)] = cp
            self.add(cp)
        self.sfx("whoosh", -12)
        self.play(LaggedStart(*anims, lag_ratio=0.12), run_time=rt)
        blk = VGroup(*copies.values())
        bars = VGroup(*[Line(blk.get_corner(UP + d) + UP * 0.08 + d * 0.12,
                             blk.get_corner(DOWN + d) + DOWN * 0.08 + d * 0.12, color=color, stroke_width=5)
                        for d in (LEFT, RIGHT)])
        nm = mtx(name + "=", color, 46).next_to(bars, LEFT, buff=0.25)
        self.sfx("pop", -12)
        self.play(Create(bars), FadeIn(nm, shift=RIGHT * 0.2), run_time=0.35)
        self.copies = copies
        self.minor = VGroup(blk, bars, nm)

    def diag_arrow(self, a, b, color):
        pa, pb = self.copies[a].get_center(), self.copies[b].get_center()
        d = (pb - pa) / np.linalg.norm(pb - pa)
        return Arrow(pa - d * 0.5, pb + d * 0.5, buff=0, color=color, stroke_width=6,
                     max_tip_length_to_length_ratio=0.12).set_z_index(8)

    def restore(self, g, rt=0.35):
        """lasers, minor work and formula leave; every tile back to full strength."""
        old = [m for m in (getattr(self, "lasers", None), getattr(self, "minor", None),
                           getattr(self, "arrows", None), getattr(self, "work", None)) if m is not None]
        self.play(*[FadeOut(m) for m in old], *[t.animate.set_opacity(1) for t in g.flat], run_time=rt)
        self.remove(*old)
        for k in ("lasers", "minor", "arrows", "work"):
            setattr(self, k, None)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        gc = (L["cx"], 2.55) if PORTRAIT else (-2.5, 0.15)
        g = self.make_grid(gc)
        lab = VGroup() if PORTRAIT else ptex([("A", INK), ("=", INK)], 54).next_to(g.par, LEFT, buff=0.25)
        inv = ptex([("A^{-1}", INK), ("=", INK), ("?", C_X)], 66)
        if PORTRAIT:
            inv.move_to([L["cx"], 4.55, 0])
        else:
            inv.move_to([gc[0] - 0.4, 2.5, 0])
        tiles = VGroup()
        for s in (r"x\neq -1", r"x\neq 4", r"x\neq 0", r"x\neq 3"):
            t = mtx(s, INK, 50 if PORTRAIT else 54)
            box = RoundedRectangle(corner_radius=0.16, width=2.75 if PORTRAIT else 2.9, height=1.05, stroke_color=DIM,
                                   stroke_width=3, fill_color=C_PANEL, fill_opacity=1)
            tiles.add(VGroup(box, t.move_to(box)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.move_to([L["cx"], -0.35, 0] if PORTRAIT else [3.85, 0.15, 0])
        self.play(Create(g.par), *([FadeIn(lab)] if len(lab) else []), LaggedStart(*[FadeIn(t, scale=0.6) for t in g.flat], lag_ratio=0.08),
                  run_time=min(1.2, max(0.6, self.at(c, "ኢንቨርስ") - 0.1)))
        self.until_at(c, "ኢንቨርስ")
        self.sfx("pop", -12)
        self.play(FadeIn(inv, shift=DOWN * 0.2), run_time=0.4)
        self.until_at(c, "ኤክስ")
        self.sfx("ding", -14)
        self.play(*[g.tiles[i][j][0].animate.set_stroke(C_X, width=5) for i, j in X_TILES],
                  *[Flash(g.tiles[i][j], color=C_X, line_length=0.2, flash_radius=0.6, num_lines=12)
                    for i, j in X_TILES], run_time=0.5)
        self.until_at(c, "የትኛው", 0.1)
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tiles], lag_ratio=0.2), run_time=0.8)
        self.play(Wiggle(inv[2], scale_value=1.3), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    def make_grid(self, center=None, ent=ENT):
        return Grid(center or G["gc"], ent)

    # ------------------------------------------------------------------ question card
    def build_card(self):
        self.build_question(Q, highlight=("invertible",))

    def beat_q1(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
        self.play(Write(self.q_stem), run_time=c.t(0.5))
        self.until_at(c, "ኢንቨርቲብል", 0.1)
        if len(self.q_hl):
            box = SurroundingRectangle(self.q_hl, color=C_BAD, buff=0.08, corner_radius=0.08)
            self.sfx("pop", -12)
            self.play(Create(box), run_time=0.4)
            self.play(Wiggle(box), run_time=max(FPS, min(0.8, c.left(0.6))))
            self.not_box = box
        self.tail(c)

    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            self.until_at(c, mk, 0.05)
            row = self.opts[i]
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), row[0].animate.set_stroke(C_ACCENT, width=4), run_time=0.3)
            for j in range(i):
                self.opts[j][0].set_stroke(DIM, width=2.5)
            self.play(Indicate(row[2], color=C_ACC, scale_factor=1.15), run_time=0.35)
        self.wait(max(FPS, c.left(0.7)))
        self.opts[3][0].set_stroke(DIM, width=2.5)
        self.tail(c)

    def reset_rows(self):
        for r in self.opts:
            r.set_opacity(1)
            r[0].set_stroke(DIM, width=2.5)

    # ------------------------------------------------------------------ trap: multiply only the diagonal (YouTube)
    def beat_trap(self, c):
        self.header(am("ወጥመዱ", 50, weight=BOLD, color=C_BAD), rt=0.35)
        g = self.make_grid((-4.0, 0.2))
        self.show_grid(g, 0.9)
        diag = [(0, 0), (1, 1), (2, 2)]
        arr = Arrow(g.pos(0, 0) + UL * 0.45, g.pos(2, 2) + DR * 0.45, buff=0, color=C_BAD, stroke_width=7,
                    max_tip_length_to_length_ratio=0.08).set_z_index(4)
        f1 = ptex([(r"1\cdot 3\cdot", INK), ("x", C_X), ("=", INK), ("3", INK), ("x", C_X)], 58).move_to([2.6, 1.4, 0])
        self.until_at(c, "ዋናውን", 0.1)
        self.sfx("whoosh", -12)
        self.play(GrowArrow(arr), *[g.tiles[i][j][0].animate.set_stroke(C_BAD, width=5) for i, j in diag],
                  run_time=0.6)
        self.play(Write(f1), run_time=0.7)
        f2 = ptex([("3x", INK), (r"\neq 0", INK), (r"\ \Rightarrow\ ", DIM), (r"x\neq 0", C_BAD)], 58)
        q = lat("?", 72, color=C_BAD, weight=BOLD)
        tag = self.badge("C", color=C_BAD, size=30)
        row2 = VGroup(f2, q, tag).arrange(RIGHT, buff=0.3).move_to([2.6, 0.2, 0])
        self.until_at(c, "ኤክስ ዜሮ", 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(f2, shift=UP * 0.2), FadeIn(q, scale=0.5), FadeIn(tag, shift=LEFT * 0.2), run_time=0.6)
        self.until_at(c, "ቀላል", 0.2)
        below = [(1, 0), (2, 0), (2, 1)]   # non-zero entries under the diagonal: not a triangular matrix
        rings = VGroup(*[SurroundingRectangle(g.tiles[i][j], color=C_X, buff=0.06, corner_radius=0.12,
                                              stroke_width=5) for i, j in below])
        note = am("triangular አይደለም!", 40, weight=BOLD, color=C_BAD).move_to([2.6, -1.05, 0])
        strike = Line(f1.get_left() + LEFT * 0.1, f1.get_right() + RIGHT * 0.1, color=C_BAD, stroke_width=6)
        self.sfx("wrong", -14)
        self.play(Create(rings), FadeIn(note, shift=UP * 0.2), Create(strike), run_time=0.6)
        self.play(Wiggle(note), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ invertible ⇔ det ≠ 0 (both)
    def beat_inv(self, c):
        head = VGroup(am("ካሬ matrix፦", 40, weight=BOLD),
                      ptex([("A^{-1}", INK), (r"\iff", INK), (r"\det A", C_DET), (r"\neq 0", C_DET)], 58)
                      ).arrange(RIGHT, buff=0.3)
        self.header(head, rt=0.45)
        k = 1.25 if PORTRAIT else 1.4
        u = np.array([1.7, 0.35, 0.0]) * k
        v0 = np.array([0.55, 1.45, 0.0]) * k
        O = np.array([L["cx"] - 1.6, 0.75, 0.0]) if PORTRAIT else np.array([-4.8, -1.25, 0.0])
        D0 = (u[0] * v0[1] - u[1] * v0[0]) / (k * k)
        s = ValueTracker(1.0)
        DT = ValueTracker(D0)

        def vv():
            return s.get_value() * v0 + (1 - s.get_value()) * 0.5 * u
        lattice = VGroup(*[Line(O + RIGHT * x * k + DOWN * 0.3, O + RIGHT * x * k + UP * 2.4 * k, color=DIM,
                                stroke_width=1.5, stroke_opacity=0.35) for x in range(0, 4)],
                         *[Line(O + UP * y * k + LEFT * 0.3, O + UP * y * k + RIGHT * 3.0 * k, color=DIM,
                                stroke_width=1.5, stroke_opacity=0.35) for y in range(0, 3)])
        para = always_redraw(lambda: Polygon(O, O + u, O + u + vv(), O + vv(), stroke_color=C_DET, stroke_width=4,
                                             fill_color=C_DET, fill_opacity=0.35))
        au = Arrow(O, O + u, buff=0, color=INK, stroke_width=6, max_tip_length_to_length_ratio=0.15).set_z_index(3)
        av = always_redraw(lambda: Arrow(O, O + vv(), buff=0, color=INK, stroke_width=6,
                                         max_tip_length_to_length_ratio=0.15).set_z_index(3))
        ro = self.readout(r"\det", DT, "", decimals=1, color=C_DET, size=48)
        if PORTRAIT:
            ro.move_to([L["cx"], 3.9 - 0.1, 0])
        else:
            ro.move_to([-3.2, 2.15, 0])
        good = VGroup(ptex([(r"\det A\neq 0", C_DET), (r"\ \Rightarrow\ A^{-1}", INK)], 52), check_mark(r=0.24))
        bad = VGroup(ptex([(r"\det A = 0", C_BAD), (r"\ \Rightarrow\ A^{-1}", INK)], 52), x_mark(r=0.24))
        for m in (good, bad):
            m.arrange(RIGHT, buff=0.3)
        legend = VGroup(good, bad).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        legend.move_to([L["cx"], -0.9, 0] if PORTRAIT else [2.6, 0.25, 0])
        fit(legend, L["max_w"] - 0.4)
        self.play(FadeIn(lattice), FadeIn(para), GrowArrow(au), FadeIn(av), FadeIn(ro), run_time=0.7)
        self.sfx("pop", -12)
        self.play(FadeIn(good, shift=RIGHT * 0.2), run_time=0.45)
        self.until_at(c, "ዲተርሚናንቱ", 0.1)
        rt = max(0.8, min(1.6, self.at(c, "ዜሮ") - c.elapsed))
        self.sfx("whoosh", -12)
        self.play(s.animate.set_value(0.0), DT.animate.set_value(0.0), run_time=rt, rate_func=smooth)
        self.until_at(c, "ዜሮ", 0.05)
        self.sfx("wrong", -14)
        seg = Line(O, O + 1.0 * u, color=C_BAD, stroke_width=8).set_z_index(4)
        self.play(FadeIn(bad, shift=RIGHT * 0.2), Create(seg), Flash(O + 0.5 * u, color=C_BAD, line_length=0.25,
                                                                         flash_radius=0.5, num_lines=12),
                  run_time=0.6)
        self.play(Circumscribe(bad, color=C_BAD), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ cofactor expansion along row 1 (YouTube)
    def beat_row1(self, c):
        self.header(ptex([(r"\det A", C_DET), ("=", INK), ("?", C_X)], 60), rt=0.35)
        g = self.make_grid()
        self.g = g
        self.show_grid(g, 0.8)
        box, signs = self.row_marks(g)
        self.sfx("pop", -12)
        self.play(Create(box), LaggedStart(*[FadeIn(s, shift=DOWN * 0.15) for s in signs], lag_ratio=0.25),
                  g.tiles[0][0][0].animate.set_stroke(C_T1, width=4), g.tiles[0][2][0].animate.set_stroke(C_T3, width=4),
                  run_time=0.7)
        self.rowbox = VGroup(box, signs)
        S = colored([r"\det A", "=", r"1\cdot M_{11}", r"-\,0\cdot M_{12}", r"+\,1\cdot M_{13}"],
                    {0: C_DET, 2: C_T1, 4: C_T3}, 52).move_to([0, G["sy"], 0])
        self.play(Write(S), run_time=1.0)
        self.until_at(c, "መሃሉ", 0.1)
        strike = Line(S[3].get_left() + LEFT * 0.05, S[3].get_right() + RIGHT * 0.05, color=C_BAD, stroke_width=6)
        z = g.tiles[0][1]
        self.sfx("pop", -10)
        self.play(Circumscribe(z, color=C_BAD, buff=0.05), z[0].animate.set_stroke(C_BAD, width=4),
                  Create(strike), run_time=0.6)
        self.until_at(c, "ሁለት ተርሞች", 0.1)
        S2 = colored([r"\det A", "=", r"1\cdot M_{11}", r"+\,1\cdot M_{13}"], {0: C_DET, 2: C_T1, 3: C_T3}, 52)
        S2.move_to([0, G["sy"], 0])
        self.play(z.animate.set_opacity(0.3), run_time=0.3)
        self.S = self.morph(S, S2, [(0, 0), (1, 1), (2, 2), (4, 3)], rt=0.6, extra_out=[strike])
        self.play(Indicate(self.S[2], color=C_T1, scale_factor=1.12), Indicate(self.S[3], color=C_T3,
                                                                              scale_factor=1.12),
                  run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    def beat_t1(self, c):
        g = self.g
        self.drop(self.rowbox, rt=0.25)
        self.cross(g, 0, rt=0.3)
        self.minor_block(g, [(1, 1), (1, 2), (2, 1), (2, 2)], C_T1, "M_{11}", rt=0.65)
        f = colored([r"M_{11}", "=", r"3\cdot x", "-", r"0\cdot(-1)", "=", "3x"], {0: C_T1, 2: C_T1, 4: C_SUB,
                                                                                    6: C_T1}, 48)
        f.move_to([G["rx"], G["fy"], 0])
        fit(f, 8.6)
        a1 = self.diag_arrow((0, 0), (1, 1), C_T1)
        a2 = self.diag_arrow((0, 1), (1, 0), C_SUB)
        self.until_at(c, "ሶስት ኤክስ", 0.15)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a1), FadeIn(f[0:3], shift=UP * 0.15), run_time=0.5)
        self.until_at(c, "ሲቀነስ ዜሮ", 0.1)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a2), FadeIn(f[3:5], shift=UP * 0.15), run_time=0.5)
        self.until_at(c, "ማለትም", 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(f[5:], shift=LEFT * 0.15), Flash(f[6], color=C_T1, line_length=0.18, flash_radius=0.4),
                  run_time=0.5)
        S3 = colored([r"\det A", "=", r"1\cdot(3x)", r"+\,1\cdot M_{13}"], {0: C_DET, 2: C_T1, 3: C_T3}, 52)
        S3.move_to([0, G["sy"], 0])
        self.S = self.morph(self.S, S3, [(0, 0), (1, 1), (3, 3)], rt=0.7, sources={2: f[6]})
        self.arrows = VGroup(a1, a2)
        self.work = f
        self.tail(c)

    def beat_t3(self, c):
        g = self.g
        self.restore(g, rt=0.4)
        self.cross(g, 2, rt=0.3)
        self.minor_block(g, [(1, 0), (1, 1), (2, 0), (2, 1)], C_T3, "M_{13}", rt=0.65)
        f = colored([r"M_{13}", "=", r"(2x+1)(-1)", "-", r"3\cdot 1", "=", r"-2x-4"],
                    {0: C_T3, 2: C_T3, 4: C_SUB, 6: C_T3}, 48)
        f.move_to([G["rx"], G["fy"], 0])
        fit(f, 8.6)
        u1 = mtx("-2x-1", C_T3, 34).next_to(f[2], DOWN, buff=0.14)
        u2 = mtx("3", C_SUB, 34).next_to(f[4], DOWN, buff=0.14)
        a1 = self.diag_arrow((0, 0), (1, 1), C_T3)
        a2 = self.diag_arrow((0, 1), (1, 0), C_SUB)
        self.until_at(c, "አሉታዊ ሁለት", 0.15)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a1), FadeIn(f[0:3], shift=UP * 0.15), run_time=0.5)
        self.play(FadeIn(u1, shift=UP * 0.1), run_time=0.35)
        self.until_at(c, "ሲቀነስ ሶስት", 0.1)
        self.sfx("whoosh", -14)
        self.play(GrowArrow(a2), FadeIn(f[3:5], shift=UP * 0.15), FadeIn(u2, shift=UP * 0.1), run_time=0.5)
        self.until_at(c, "ማለትም", 0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(f[5:], shift=LEFT * 0.15), Flash(f[6], color=C_T3, line_length=0.18, flash_radius=0.5),
                  run_time=0.5)
        S4 = colored([r"\det A", "=", r"1\cdot(3x)", r"+\,1\cdot(-2x-4)"], {0: C_DET, 2: C_T1, 3: C_T3}, 52)
        S4.move_to([0, G["sy"], 0])
        self.S = self.morph(self.S, S4, [(0, 0), (1, 1), (2, 2)], rt=0.7, sources={3: f[6]})
        self.arrows = VGroup(a1, a2)
        self.work = VGroup(f, u1, u2)
        self.play(Indicate(self.S[3], color=C_T3, scale_factor=1.08), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)

    def beat_det(self, c):
        g = self.g
        self.restore(g, rt=0.35)
        aside = colored(["3x", "-", "2x", "=", "x", r",\qquad", "-4"], {0: C_T1, 2: C_T3, 4: C_DET, 6: C_DET}, 56)
        aside.move_to([G["rx"], 0.9, 0])
        self.until_at(c, "ሲደመሩ", 0.05)
        self.play(Indicate(self.S[2], color=C_T1, scale_factor=1.1), Indicate(self.S[3], color=C_T3, scale_factor=1.1),
                  FadeIn(aside[:5], shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(aside[5:], shift=UP * 0.2), run_time=0.35)
        self.until_at(c, "ኤክስ ሲቀነስ", 0.15)
        S5 = colored([r"\det A", "=", r"1\cdot(3x)", r"+\,1\cdot(-2x-4)", "=", "x-4"],
                     {0: C_DET, 2: C_T1, 3: C_T3, 5: C_DET}, 52).move_to([0, G["sy"], 0])
        fit(S5, L["max_w"])
        self.S = self.morph(self.S, S5, [(0, 0), (1, 1), (2, 2), (3, 3)], rt=0.6, sources={5: aside})
        bx = SurroundingRectangle(self.S[5], color=C_DET, buff=0.12, corner_radius=0.1, stroke_width=5)
        self.sfx("ding", -10)
        self.header(ptex([(r"\det A", C_DET), ("=", INK), ("x-4", C_DET)], 60), rt=0.35)
        self.play(Create(bx), Flash(self.S[5], color=C_DET, line_length=0.25, flash_radius=0.6),
                  run_time=max(0.3, min(0.7, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ det = 0 only at x = 4 (both)
    def beat_zero(self, c):
        self.header(ptex([(r"\det A", C_DET), ("=", INK), ("x-4", C_DET)], 58), rt=0.35)
        if PORTRAIT:
            ax = Axes(x_range=[-2, 6.5, 1], y_range=[-6, 3, 1], x_length=6.0, y_length=4.4,
                      axis_config=dict(color=DIM, stroke_width=3, include_tip=False, tick_size=0.06))
            ax.move_to([L["cx"], 1.75, 0])
        else:
            ax = Axes(x_range=[-2, 6.5, 1], y_range=[-6, 3, 1], x_length=7.8, y_length=4.6,
                      axis_config=dict(color=DIM, stroke_width=3, include_tip=False, tick_size=0.06))
            ax.move_to([-1.9, 0.15, 0])
        xl = VGroup(*[mtx(str(v) if v >= 0 else "-%d" % -v, DIM, 26).next_to(ax.c2p(v, 0), DOWN, buff=0.12)
                      for v in range(-2, 7) if v != 0])
        yl = VGroup(*[mtx(str(v) if v >= 0 else "-%d" % -v, DIM, 26).next_to(ax.c2p(0, v), LEFT, buff=0.12)
                      for v in (-4, -2, 2)])
        tx = lat("x", 30, color=C_X, weight=BOLD).next_to(ax.x_axis.get_right(), UP, buff=0.12)
        ty = mtx(r"\det", C_DET, 32).next_to(ax.y_axis.get_top(), RIGHT, buff=0.12)
        line = ax.plot(lambda x: x - 4, x_range=[-2, 6.5], color=C_DET, stroke_width=5)
        xT = ValueTracker(-1.5)
        DT = ValueTracker(-5.5)
        DT.add_updater(lambda m: m.set_value(xT.get_value() - 4))
        self.add(DT)
        dot = always_redraw(lambda: Dot(ax.c2p(xT.get_value(), xT.get_value() - 4), radius=0.11, color=C_X)
                            .set_z_index(8))
        drop = always_redraw(lambda: DashedLine(ax.c2p(xT.get_value(), 0), ax.c2p(xT.get_value(), xT.get_value() - 4),
                                                color=C_X, stroke_width=2.5, dash_length=0.06))
        rx = self.readout("x", xT, "", decimals=1, color=C_X, size=46)
        rd = self.readout(r"\det", DT, "", decimals=1, color=C_DET, size=46)
        if PORTRAIT:
            VGroup(rx, rd).arrange(RIGHT, buff=0.8).move_to([L["cx"], -0.85, 0])
        else:
            VGroup(rx, rd).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([4.75, 1.25, 0])
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(tx), FadeIn(ty), run_time=0.6)
        self.play(Create(line), run_time=0.6)
        self.play(FadeIn(dot), FadeIn(drop), FadeIn(rx), FadeIn(rd), run_time=0.3)
        t_hit = self.at(c, "ዜሮ ይሆናል")
        self.play(xT.animate.set_value(4.0), run_time=max(1.0, min(2.6, t_hit - c.elapsed - 0.05)), rate_func=smooth)
        c.until(t_hit)
        ring = Circle(radius=0.22, color=C_BAD, stroke_width=6).move_to(ax.c2p(4, 0)).set_z_index(9)
        lab = VGroup(ptex([("A^{-1}", C_BAD)], 42), x_mark(r=0.2)).arrange(RIGHT, buff=0.15)
        lab.next_to(ring, UL, buff=0.12).set_z_index(9)
        self.sfx("wrong", -12)
        self.play(Create(ring), Flash(ring, color=C_BAD, line_length=0.25, flash_radius=0.4, num_lines=12),
                  FadeIn(lab, shift=UP * 0.15), rd.animate.set_color(C_BAD), run_time=0.6)
        self.until_at(c, "ስለዚህ", 0.1)
        res = VGroup(ptex([(r"x\neq 4", C_GOOD), (r"\ \Rightarrow\ \det A\neq 0", INK)], 50), check_mark(r=0.22))
        res.arrange(RIGHT, buff=0.25)
        rb = SurroundingRectangle(res, color=C_GOOD, buff=0.2, corner_radius=0.14, stroke_width=4,
                                  fill_color=C_PANEL, fill_opacity=0.95)
        chip = VGroup(rb, res)
        if PORTRAIT:
            chip.move_to([L["cx"], -1.7, 0])
        else:
            chip.move_to([4.75, -1.0, 0])
        fit(chip, (L["max_w"] - 0.2) if PORTRAIT else 4.6)
        self.sfx("ding", -10)
        self.play(FadeIn(chip, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(res[0][0], color=C_GOOD), run_time=max(FPS, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ check x = 4 (YouTube)
    def beat_check(self, c):
        self.header(VGroup(am("ማረጋገጫ፦", 44, weight=BOLD, color=C_GOOD),
                           ptex([("x", C_X), ("=4", C_X)], 60)).arrange(RIGHT, buff=0.3), rt=0.35)
        g = self.make_grid()
        self.show_grid(g, 0.7)
        self.until_at(c, "ኤክስ አራት", 0.1)
        new = {(1, 0): "9", (2, 2): "4"}
        anims = []
        for (i, j), v in new.items():
            t = g.tiles[i][j]
            nt = mtx(v, C_X, G["ts"] + 4).move_to(t[0]).set_z_index(5)
            anims += [Transform(t[1], nt), t[0].animate.set_stroke(C_X, width=5),
                      Flash(t, color=C_X, line_length=0.2, flash_radius=0.6, num_lines=12)]
        self.sfx("pop", -10)
        self.play(*anims, run_time=0.6)
        l1 = colored([r"1\cdot(3\cdot 4-0\cdot(-1))", "=", "12"], {0: C_T1, 2: C_T1}, 46)
        l2 = colored([r"1\cdot(9\cdot(-1)-3\cdot 1)", "=", "-12"], {0: C_T3, 2: C_T3}, 46)
        lines = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([G["rx"], 1.0, 0])
        self.until_at(c, "አስራ ሁለት", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(l1, shift=RIGHT * 0.2), run_time=0.45)
        self.play(FadeIn(l2, shift=RIGHT * 0.2), run_time=0.45)
        l3 = colored([r"\det A", "=", "12-12", "=", "0"], {0: C_DET, 4: C_DET}, 56)
        res = VGroup(l3, check_mark(r=0.26)).arrange(RIGHT, buff=0.3).move_to([G["rx"], -0.9, 0])
        self.until_at(c, "ዜሮ ይመጣል", 0.1)
        self.sfx("ding", -10)
        self.play(FadeIn(l3, shift=UP * 0.2), FadeIn(res[1], scale=0.5), run_time=0.5)
        bx = SurroundingRectangle(l3[4], color=C_DET, buff=0.12, corner_radius=0.1, stroke_width=5)
        self.play(Create(bx), run_time=max(FPS, min(0.6, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ after the reveal (YouTube)
    def beat_why(self, c):
        s = 30
        items = [(0, "በአሉታዊ አንድ", r"x=-1:\ \det=-5\neq 0"),
                 (2, "በዜሮ", r"x=0:\ \det=-4\neq 0"),
                 (3, "በሶስት", r"x=3:\ \det=-1\neq 0")]
        for i, mk, tex in items:
            self.until_at(c, mk, 0.05)
            ch = self.row_chip(i, [mtx(tex, C_BAD, s)], C_BAD)
            self.sfx("pop", -14)
            self.play(self.opts[i].animate.set_opacity(1), FadeIn(ch, shift=LEFT * 0.2), run_time=0.45)
        self.tail(c)

    def beat_tip(self, c):
        head = am("የፈተና ምክር", 44, weight=BOLD, color=C_ACC)
        l1 = VGroup(am("1. ዜሮ ያለበትን row ምረጡ፦", 34, weight=BOLD),
                    ptex([("(1", INK), (r"\;\;0\;\;", C_ROW), ("1)", INK)], 50)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(am("2. invertible", 34, weight=BOLD),
                    ptex([(r"\iff", INK), (r"\det A\neq 0", C_DET)], 48)).arrange(RIGHT, buff=0.25)
        l3 = VGroup(am("3. ያገኛችሁትን x መልሳችሁ አስገብታችሁ ፈትሹ፦", 34, weight=BOLD),
                    ptex([("x=4", C_X), (r"\Rightarrow", INK), (r"\det A=0", C_DET)], 46)).arrange(RIGHT, buff=0.3)
        content = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        head.set_x(content.get_x())
        fit(content, L["max_w"] - 0.8)
        box = SurroundingRectangle(content, buff=0.45, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 0.3)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.1))
        self.until_at(c, "ዜሮ ያለበትን", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.5)
        self.wait(0.6)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.5)
        self.until_at(c, "ከዚያ", 0.2)
        self.sfx("ding", -12)
        self.play(FadeIn(l3, shift=UP * 0.2), run_time=0.5)
        self.play(Circumscribe(l3, color=C_ACC), run_time=max(0.3, min(1.0, c.left(0.6))))
        self.tail(c)

    # ------------------------------------------------------------------ TikTok: the expansion in one cue
    def beat_tt_det(self, c):
        g = self.make_grid()
        box, signs = self.row_marks(g)
        self.show_grid(g, 0.6)
        self.play(Create(box), FadeIn(signs), run_time=0.35)
        f = colored([r"\det A", "=", r"1\cdot(3x)", r"+\,1\cdot(-2x-4)"], {0: C_DET, 2: C_T1, 3: C_T3}, 46)
        f.move_to([L["cx"], 0.95, 0])
        fit(f, L["max_w"] - 0.2)
        self.play(FadeIn(f[0:2]), run_time=0.25)

        def minor(col, color, part):
            crossed = [(0, j) for j in range(3)] + [(i, col) for i in (1, 2)]
            keep = [(i, j) for i in (1, 2) for j in range(3) if j != col]
            self.play(*[g.tiles[i][j].animate.set_opacity(0.25) for i, j in crossed],
                      *[g.tiles[i][j][0].animate.set_stroke(color, width=5) for i, j in keep], run_time=0.35)
            src = VGroup(*[g.tiles[i][j] for i, j in keep])
            self.sfx("pop", -12)
            self.play(TransformFromCopy(src, f[part]), run_time=0.55)
            self.play(*[t.animate.set_opacity(1) for t in g.flat],
                      *[g.tiles[i][j][0].animate.set_stroke(DIM, width=2.5) for i, j in keep], run_time=0.25)
        minor(0, C_T1, 2)
        minor(2, C_T3, 3)
        self.until_at(c, "ኤክስ ሲቀነስ", 0.15)
        res = colored(["=", "x-4"], {1: C_DET}, 72).next_to(f, DOWN, buff=0.45).align_to(f[1], LEFT)
        self.sfx("ding", -10)
        self.play(FadeIn(res, shift=UP * 0.2), run_time=0.45)
        bx = SurroundingRectangle(res[1], color=C_DET, buff=0.14, corner_radius=0.1, stroke_width=5)
        self.play(Create(bx), Flash(res[1], color=C_DET, line_length=0.25, flash_radius=0.7),
                  run_time=max(FPS, min(0.7, c.left(0.6))))
        self.tail(c)

    def beat_tt_tip(self, c):
        head = am("አስታውሱ", 46, weight=BOLD, color=C_ACC)
        r1 = VGroup(lat("invertible", 38, weight=BOLD), ptex([(r"\iff", INK), (r"\det A\neq 0", C_DET)], 54)
                    ).arrange(RIGHT, buff=0.25)
        r2 = VGroup(ptex([(r"\det A=0", C_BAD), (r"\ \Rightarrow\ A^{-1}", INK)], 54), x_mark(r=0.22)
                    ).arrange(RIGHT, buff=0.25)
        r3 = ptex([(r"\det A = x-4", C_DET), (r"\ \Rightarrow\ ", INK), (r"x\neq 4", C_GOOD)], 54)
        content = VGroup(head, r1, r2, r3).arrange(DOWN, buff=0.5)
        fit(content, L["max_w"] - 0.6)
        box = SurroundingRectangle(content, buff=0.4, corner_radius=0.25, color=C_ACC, stroke_width=3,
                                   fill_color="#1A1A12", fill_opacity=1)
        VGroup(box, content).move_to(L["cx"] * RIGHT + UP * 1.4)
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(head), run_time=c.t(0.12))
        self.until_at(c, "ዲተርሚናንቱ", 0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(r3, shift=UP * 0.2), run_time=0.4)
        self.play(Circumscribe(r1, color=C_ACC), run_time=max(FPS, min(0.8, c.left(0.6))))
        self.tail(c)


# =============================================================== YouTube 16:9
class YouTube(Q10):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.clear(c.t(0.06))
            self.beat_brand(c)
        self.build_card()
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.remove(self.brand)
            self.beat_q1(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.clear(c.t(0.04))
            self.beat_trap(c)
        with self.cue("inv") as c:
            self.clear(c.t(0.04))
            self.beat_inv(c)
        with self.cue("row1") as c:
            self.clear(c.t(0.04))
            self.beat_row1(c)
        with self.cue("t1") as c:
            self.beat_t1(c)
        with self.cue("t3") as c:
            self.beat_t3(c)
        with self.cue("det") as c:
            self.beat_det(c)
        with self.cue("zero") as c:
            self.clear(c.t(0.04))
            self.beat_zero(c)
        with self.cue("check") as c:
            self.clear(c.t(0.04))
            self.beat_check(c)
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
            self.beat_next(c, 11, "የኳስ (sphere) surface area")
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
            self.clear(c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            for row in self.opts:
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=c.t(0.06))
            self.tail(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("inv") as c:
            self.clear(c.t(0.04))
            self.beat_inv(c)
        with self.cue("tt_det") as c:
            self.clear(c.t(0.04))
            self.beat_tt_det(c)
        with self.cue("zero") as c:
            self.clear(c.t(0.04))
            self.beat_zero(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_rows()
            self.beat_answer(c, "B", VERDICT)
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
