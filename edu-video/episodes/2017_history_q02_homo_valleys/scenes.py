"""2017 E.C. History · Question 2 — where in Ethiopia were the major Genus Homo finds? The Awash and Omo valleys (B).

No key is published for this paper; answer determined independently (see question.md, "Answer check": A overlaps B
because the Middle Awash lies inside the Afar region; B is the textbook pair of sites).
What the animation shows — a DIG MAP of Ethiopia:
    * hook: a dirt-covered find on the map, an excavation brush sweeps the dirt away and a skull appears; Aksum's
      stele and the river valleys each get a "?"
    * the trap (Lucy was found in Afar → A) and who belongs to Genus Homo: Lucy (Australopithecus, gray) vs
      Homo erectus / Homo sapiens under a gold "Genus Homo" brace
    * the Awash river draws from the central highlands into the Afar lowlands (Afar region shaded orange);
      Herto pin + dig square, the brush reveals a skull, a live readout counts to ≈160,000 years
    * the Omo river draws south into Lake Turkana; Omo Kibish pin, brush, readout ≈195,000 years
    * a TIMELINE RULER (today → 200,000 years ago) collects every find; Aksum's stele lands at ≈2,000 years, a
      sliver from "today": far too recent for Homo fossils (×80 younger than Herto)
    * honest note: Herto lies inside the Afar region, so A is not absurd — but Afar is a whole region, the
      pair of sites is two valleys (valley + valley), as the textbook says
Ages: Omo Kibish ≈195,000 yrs (Omo I, 2005 dating; re-dated ≥230,000 in 2022 — we show the textbook figure),
Herto ≈160,000 yrs (Homo sapiens idaltu), Aksum ≈ 1st c. AD → ≈2,000 years ago, Lucy ≈3.2 million yrs (Hadar, Afar).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (AFAR, AWASH, BONE, C_AFAR, C_AKSUM, C_AWASH, C_HOMO, C_LUCY, C_OMO, DIRT, OMO,  # noqa: E402
                        SITES, EthMap, brush, skull, stele)

Q = json.loads((HERE / "script.json").read_text())["question"]
C_OK = C_GOOD

if PORTRAIT:
    P = dict(map_c=np.array([-0.3, 3.3, 0]), map_w=4.6, panel=np.array([-0.3, 0.75, 0]),
             ro_name=np.array([-0.3, 0.95, 0]), ro_val=np.array([-0.3, 0.2, 0]),
             ruler=(-3.2, 2.6, -1.25), tick=17, mark=19, ro=46)
else:
    P = dict(map_c=np.array([-3.5, 0.8, 0]), map_w=5.4, panel=np.array([3.4, 1.0, 0]),
             dig=np.array([3.4, 1.75, 0]), ro_name=np.array([3.4, 0.2, 0]), ro_val=np.array([3.4, -0.45, 0]),
             ruler=(-6.3, 6.3, -2.05), tick=18, mark=20, ro=46)
YMAX = 200_000


def fmt_years(v):
    return f"≈ {int(round(v)):,} ዓመት"


class Ruler(VGroup):
    """linear 'years ago' ruler: today (0) on the left → 200,000 years ago on the right."""

    def __init__(self):
        super().__init__()
        x0, x1, y = P["ruler"]
        self.x0, self.x1, self.y = x0, x1, y
        self.bar = Line([x0, y, 0], [x1, y, 0], color=DIM, stroke_width=6)
        arrow = Triangle(fill_color=DIM, fill_opacity=1, stroke_width=0).scale(0.09).rotate(-PI / 2).move_to([x1 + 0.08, y, 0])
        self.ticks, self.labels = VGroup(), VGroup()
        for v, s in ((0, "ዛሬ"), (50_000, "50 ሺህ"), (100_000, "100 ሺህ"), (150_000, "150 ሺህ"), (200_000, "200 ሺህ")):
            self.ticks.add(Line([self.x(v), y - 0.11, 0], [self.x(v), y + 0.11, 0], color=INK, stroke_width=3))
            self.labels.add(am(s, P["tick"], color=DIM).move_to([self.x(v), y - 0.3, 0]))
        self.cap = am("ዓመታት በፊት →", P["tick"], color=DIM).next_to(self.labels[-1], LEFT, buff=0.3)
        self.cap.next_to(self.bar, DOWN, buff=0.45).align_to(self.bar, RIGHT)
        self.add(self.bar, arrow, self.ticks, self.labels, self.cap)

    def x(self, v):
        return self.x0 + v / YMAX * (self.x1 - self.x0)

    def mark(self, v, name, color, up=0.0):
        tri = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.1).rotate(PI)
        tri.move_to([self.x(v), self.y + 0.17, 0])
        lbl = lat(name, P["mark"], color=color, weight=BOLD).next_to(tri, UP, buff=0.06).shift(UP * up)
        return VGroup(tri, lbl).set_z_index(5)


class DigBox(VGroup):
    """a dig square: a skull under a grid of dirt clods; reveal() = brush sweep removing the dirt."""

    def __init__(self, center, w=2.6, h=1.8, sk_color=BONE):
        super().__init__()
        self.frame = RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color="#3B2A1A", fill_opacity=1,
                                      stroke_color="#A16207", stroke_width=4).move_to(center)
        strings = VGroup(*[DashedLine(self.frame.get_top() + RIGHT * w * f, self.frame.get_bottom() + RIGHT * w * f,
                                      color="#A16207", stroke_width=2, dash_length=0.08)
                           for f in (-1 / 6, 1 / 6)])
        self.skull = skull(h * 0.62, bone=sk_color).move_to(center)
        rng = np.random.default_rng(3)
        nx, ny = 9, 6
        cw, chh = w / nx, h / ny
        self.dirt = VGroup()
        for j in range(ny):
            row = range(nx) if j % 2 == 0 else range(nx - 1, -1, -1)   # zigzag order = brush order
            for i in row:
                col = interpolate_color(ManimColor(DIRT), ManimColor("#5B3A1E"), rng.uniform(0, 1))
                sq = RoundedRectangle(corner_radius=0.05, width=cw * 1.08, height=chh * 1.1, fill_color=col,
                                      fill_opacity=1, stroke_width=0)
                sq.move_to(self.frame.get_corner(UL) + RIGHT * cw * (i + 0.5) + DOWN * chh * (j + 0.5))
                self.dirt.add(sq)
        self.strings = strings
        self.add(self.frame, self.skull, self.dirt, strings)
        self.brush = brush(0.9).move_to(self.frame.get_corner(UL) + UP * 0.2)
        self.nx, self.ny, self.cw, self.chh = nx, ny, cw, chh

    def sweep_path(self):
        pts = []
        tl = self.frame.get_corner(UL)
        for j in range(self.ny):
            y = -self.chh * (j + 0.5)
            a, b = (0.2, self.nx * self.cw - 0.2) if j % 2 == 0 else (self.nx * self.cw - 0.2, 0.2)
            pts += [tl + np.array([a, y, 0]) + UP * 0.35 + RIGHT * 0.25, tl + np.array([b, y, 0]) + UP * 0.35 + RIGHT * 0.25]
        return VMobject().set_points_as_corners(pts)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def reveal(self, box, rt):
        """brush sweeps the dig box; dirt clods vanish in the brush's order; the skull pops."""
        self.add(box.brush.set_z_index(8))
        path = box.sweep_path()
        self.sfx("whoosh", -14)
        self.play(MoveAlongPath(box.brush, path, rate_func=linear),
                  LaggedStart(*[FadeOut(d, shift=UP * 0.06, scale=0.6) for d in box.dirt], lag_ratio=0.12),
                  run_time=rt)
        box.remove(box.dirt)
        self.remove(*box.dirt)
        self.sfx("pop", -8)
        self.play(FadeOut(box.brush, shift=UR * 0.3), Flash(box.skull, color=C_HOMO, line_length=0.25, num_lines=12,
                                                            flash_radius=box.skull.height * 0.6), run_time=0.4)

    def readout(self, v0=0):
        self.ro_v = ValueTracker(v0)
        cache = {}
        self.ro_col = INK

        def mk():
            v = self.ro_v.get_value()
            v = round(v / 1000) * 1000
            key = (v, self.ro_col)
            if key not in cache:
                cache[key] = am(fmt_years(v), P["ro"], color=self.ro_col, weight=BOLD)
            return cache[key].copy().move_to(P["ro_val"])
        self.ro = always_redraw(mk)
        return self.ro

    def build_map(self, w=None, center=None):
        m = EthMap(w or P["map_w"])
        m.move_to(center if center is not None else P["map_c"])
        m.poly.set_fill("#1C3B2A").set_stroke("#4ADE80", 3)
        return m

    def site_pin(self, m, key, color, label=None, side=RIGHT, size=None):
        pt = m.ll(*SITES[key])
        sq = Square(0.26, stroke_color=color, stroke_width=3, fill_color="#0B0B0F", fill_opacity=0.9).move_to(pt)
        grid = VGroup(Line(sq.get_top(), sq.get_bottom()), Line(sq.get_left(), sq.get_right())).set_stroke(color, 1.5)
        g = VGroup(sq, grid, Dot(pt, radius=0.05, color=color))
        if label:
            t = lat(label, size or P["mark"], color=color, weight=BOLD).next_to(sq, side, buff=0.1)
            g.add(t)
        return g.set_z_index(6)

    # ------------------------------------------------------------------ hook: dig map + two question marks
    def beat_hook(self, c):
        title = am("የሰው ዘር ቅሪት የት ተገኘ?", L["title"] - 14, weight=BOLD)
        title.to_edge(UP, buff=0.5)
        fit(title).set_x(L["cx"])
        if PORTRAIT:
            title.set_y(4.85)
        if PORTRAIT:
            m = self.build_map(4.8, np.array([-0.3, 1.95, 0]))
            box = DigBox(np.array([-0.3, -1.25, 0]), w=2.4, h=1.5)
        else:
            m = self.build_map(4.6, np.array([-2.4, -0.35, 0]))
            box = DigBox(np.array([3.3, -0.35, 0]), w=2.8, h=2.0)
        link = DashedLine(m.ll(39.2, 9.0), box.frame.get_left() if not PORTRAIT else box.frame.get_top(),
                          color="#A16207", stroke_width=3, dash_length=0.1)
        spot = Dot(m.ll(39.2, 9.0), radius=0.09, color="#A16207")
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), DrawBorderThenFill(m.poly), FadeIn(box, scale=0.8),
                  run_time=min(0.8, c.t(0.1)))
        self.play(FadeIn(spot, scale=0.4), Create(link), run_time=0.3)
        self.reveal(box, c.t(0.22))
        c.until(self.at(c, "አክሱም"))
        st = stele(0.42).move_to(m.ll(*SITES["aksum"]), aligned_edge=DOWN).shift(DOWN * 0.05)
        st_l = lat("Aksum", 22, color=C_AKSUM, weight=BOLD).next_to(st, LEFT, buff=0.1)
        self.sfx("pop", -10)
        self.play(GrowFromEdge(st, DOWN), FadeIn(st_l), run_time=c.t(0.08))
        c.until(self.at(c, "ወንዞች"))
        aw = m.river(AWASH, C_AWASH, 5)
        om = m.river(OMO, C_OMO, 5)
        self.play(Create(aw), Create(om), run_time=c.t(0.12))
        qs = VGroup(lat("?", 44, color=C_ACC, weight=BOLD).next_to(st, RIGHT, buff=0.08),
                    lat("?", 44, color=C_ACC, weight=BOLD).move_to(m.ll(40.0, 7.2)),
                    lat("?", 52, color=C_ACC, weight=BOLD).next_to(box.skull, UR, buff=-0.05))
        self.sfx("pop", -8)
        self.play(LaggedStart(*[FadeIn(q, scale=0.4) for q in qs], lag_ratio=0.2), run_time=min(0.6, c.left(0.4)))
        self.play(Wiggle(title), run_time=max(1 / 30, c.left(0.6)))
        self.hook = VGroup(title, m, box, link, spot, st, st_l, aw, om, qs)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, mk in enumerate(("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_AFAR, width=5), A[2].animate.set_color(C_AFAR), run_time=c.t(0.1))
        chip1 = self.row_chip(0, [skull(0.32, bone=C_LUCY), lat("Lucy → Afar", 24, color=C_AFAR, weight=BOLD)],
                              color=C_AFAR)
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን ሉሲ"))
        chip2 = self.row_chip(0, [skull(0.32, bone=C_LUCY), lat("Lucy", 24, color=C_LUCY, weight=BOLD),
                                  MathTex(r"\overset{?}{=}", font_size=40, color=C_ACC),
                                  lat("Homo", 24, color=C_HOMO, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.1))
        self.play(Wiggle(chip2), Indicate(self.q_hl if len(self.q_hl) else self.q_stem, color=C_HOMO, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        A = self.opts[0]
        A[0].set_stroke(DIM, width=2.5)
        A[2].set_color(INK)

    # ------------------------------------------------------------------ who is Genus Homo?
    def beat_homo(self, c):
        ground = Line(LEFT * 5.6, RIGHT * 5.6, color="#57534E", stroke_width=5).shift(DOWN * 0.9)
        specs = [("Lucy", "Australopithecus", "≈ 3.2 ሚሊዮን ዓመት · Afar", C_LUCY, 1.05),
                 ("Homo erectus", "", "", C_HOMO, 1.25),
                 ("Homo sapiens", "እኛ", "", C_HOMO, 1.35)]
        cols = VGroup()
        for i, (nm, sub, note, col, s) in enumerate(specs):
            sk = skull(s, bone=BONE if col == C_HOMO else C_LUCY)
            if i == 0:
                sk.stretch(0.86, 0)
            sk.move_to([-3.9 + 3.9 * i, 0.15, 0]).align_to(ground, DOWN).shift(UP * 0.05)
            t1 = lat(nm, 28, color=col, weight=BOLD).next_to(ground, DOWN, buff=0.22).set_x(sk.get_x())
            parts = [sk, t1]
            if sub:
                t2 = (lat if sub.isascii() else am)(sub, 22, color=DIM).next_to(t1, DOWN, buff=0.1)
                parts.append(t2)
            cols.add(VGroup(*parts))
        lucy_note = am(specs[0][2], 22, color=C_LUCY).next_to(cols[0][0], UP, buff=0.25)
        self.play(Create(ground), run_time=c.t(0.05))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(cl[0], shift=UP * 0.4) for cl in cols[1:]], lag_ratio=0.3),
                  LaggedStart(*[FadeIn(VGroup(*cl[1:])) for cl in cols[1:]], lag_ratio=0.3), run_time=c.t(0.14))
        c.until(self.at(c, "ሆሞ ሳፒየንስን"))
        self.play(Indicate(cols[2], color=C_HOMO, scale_factor=1.1), run_time=c.t(0.08))
        c.until(self.at(c, "የሰው ዘር"))
        br = Brace(VGroup(cols[1][0], cols[2][0]), UP, color=C_HOMO)
        br_t = lat("Genus Homo", 34, color=C_HOMO, weight=BOLD).next_to(br, UP, buff=0.12)
        self.sfx("ding", -12)
        self.play(GrowFromCenter(br), Write(br_t), run_time=c.t(0.1))
        c.until(self.at(c, "ሉሲ ግን"))
        self.play(FadeIn(cols[0][0], shift=UP * 0.4), FadeIn(VGroup(*cols[0][1:])), FadeIn(lucy_note), run_time=c.t(0.08))
        x = x_mark(r=0.24).next_to(cols[0][0], RIGHT, buff=0.1).shift(UP * 0.3)
        no = am("Homo አይደለችም", 24, color=C_BAD, weight=BOLD).next_to(cols[0][2], DOWN, buff=0.12)
        self.sfx("wrong", -10)
        self.play(FadeIn(x, scale=0.5), FadeIn(no, shift=UP * 0.1), Indicate(cols[0][2], color=C_LUCY),
                  run_time=min(0.6, c.left(0.5)))
        self.wait(max(0, c.left(0.95)))

    # ------------------------------------------------------------------ map lab
    def beat_awash(self, c):
        m = self.build_map()
        self.m = m
        afar = m.region(AFAR, C_AFAR, 0.0).set_stroke(opacity=0)
        afar_l = lat("Afar", 22, color=C_AFAR, weight=BOLD).move_to(m.ll(41.0, 12.9))
        self.afar, self.afar_l = afar, afar_l
        self.play(DrawBorderThenFill(m.poly), run_time=c.t(0.12))
        src = m.ll(*AWASH[0])
        high = VGroup(Dot(src, radius=0.07, color=C_AWASH),
                      am("ደጋ", 20, color=C_AWASH).next_to(src, LEFT, buff=0.08))
        c.until(self.at(c, "ከመሃል"))
        self.play(FadeIn(high, scale=0.6), run_time=0.3)
        aw = m.river(AWASH, C_AWASH, 6)
        aw_l = lat("Awash", 22, color=C_AWASH, weight=BOLD).move_to(m.ll(39.3, 7.9))
        self.add(afar)
        self.play(Create(aw), afar.animate.set_fill(opacity=0.28).set_stroke(opacity=0.8), FadeIn(afar_l),
                  FadeIn(aw_l), run_time=c.t(0.35), rate_func=linear)
        c.until(self.at(c, "ቆላ"))
        lake = Ellipse(width=0.16, height=0.12, fill_color=C_AWASH, fill_opacity=1, stroke_width=0).move_to(m.ll(*AWASH[-1]))
        self.play(FadeIn(lake, scale=0.4), Indicate(afar_l, color=C_AFAR, scale_factor=1.3), run_time=min(0.6, c.left(0.4)))
        self.aw = VGroup(aw, aw_l, lake, high)

    def find(self, c, key, name, years, color, word_pin, word_years, label_side):
        """pin on the map + dig box reveal + live age readout + ruler mark."""
        m = self.m
        c.until(self.at(c, word_pin))
        pin = self.site_pin(m, key, color, label=name.split(" · ")[0].split()[-1], side=label_side)
        self.sfx("pop", -10)
        self.play(FadeIn(pin, shift=DOWN * 0.4), Flash(m.ll(*SITES[key]), color=color, line_length=0.18,
                                                       flash_radius=0.25), run_time=c.t(0.07))
        box = DigBox(P["dig"], w=2.6, h=1.8)
        link = DashedLine(pin[0].get_right(), box.frame.get_left(), color=color, stroke_width=2.5, dash_length=0.1)
        self.play(FadeIn(box, scale=0.85), Create(link), run_time=c.t(0.06))
        self.reveal(box, c.t(0.2))
        nm = am(name, 30, color=color, weight=BOLD).move_to(P["ro_name"])
        self.play(FadeIn(nm, shift=UP * 0.15), run_time=0.3)
        c.until(self.at(c, word_years))
        if not hasattr(self, "ruler"):
            self.ruler = Ruler()
            self.marks = {}
            self.play(FadeIn(self.ruler), run_time=0.4)
        self.ro_col = color
        self.ro_v.set_value(0)
        self.add(self.ro)
        mk = self.ruler.mark(years, name.split(" · ")[0].split()[-1], color)
        dot = mk[0].copy().move_to([self.ruler.x(0), mk[0].get_y(), 0])
        self.play(self.ro_v.animate.set_value(years), dot.animate.move_to(mk[0]), run_time=c.t(0.16), rate_func=smooth)
        self.remove(dot)
        self.sfx("ding", -12)
        self.play(FadeIn(mk), run_time=0.3)
        self.marks[key] = mk
        self.panel = VGroup(box, link, nm)
        self.pins = getattr(self, "pins", {})
        self.pins[key] = pin

    def clear_panel(self, rt=0.35):
        self.ro.suspend_updating()
        self.drop(self.panel, self.ro, rt=rt)
        self.ro.resume_updating()

    def beat_herto(self, c):
        self.readout()
        self.find(c, "herto", "Herto · Homo sapiens", 160_000, C_AWASH, "ሄርቶ", "አንድ መቶ", RIGHT)
        self.play(Indicate(self.ro, color=C_AWASH, scale_factor=1.1), run_time=max(1 / 30, c.left(0.6)))

    def beat_omo(self, c):
        m = self.m
        self.clear_panel(c.t(0.06))
        src = m.ll(*OMO[0])
        om = m.river(OMO, C_OMO, 6)
        om_l = lat("Omo", 22, color=C_OMO, weight=BOLD).move_to(m.ll(37.75, 6.9))
        self.play(FadeIn(Dot(src, radius=0.07, color=C_OMO), scale=0.5), run_time=0.25)
        c.until(self.at(c, "ወደ ደቡብ"))
        self.play(Create(om), FadeIn(om_l), run_time=c.t(0.3), rate_func=linear)
        c.until(self.at(c, "ቱርካና"))
        lake = Ellipse(width=0.22, height=0.62, fill_color=C_OMO, fill_opacity=0.9, stroke_width=0)
        lake.move_to(m.ll(36.1, 4.5), aligned_edge=UP)
        lake_l = lat("L. Turkana", 18, color=C_OMO).next_to(lake, RIGHT, buff=0.08)
        self.play(GrowFromEdge(lake, UP), FadeIn(lake_l), run_time=min(0.8, c.left(0.5)))
        self.om = VGroup(om, om_l, lake, lake_l)

    def beat_kibish(self, c):
        self.find(c, "kibish", "Omo Kibish · Homo sapiens", 195_000, C_OMO, "ኦሞ ኪቢሽ", "አንድ መቶ", LEFT)
        self.play(Indicate(self.marks["kibish"], color=C_OMO, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    def beat_aksum(self, c):
        m = self.m
        self.clear_panel(c.t(0.05))
        pt = m.ll(*SITES["aksum"])
        st = stele(0.42).move_to(pt, aligned_edge=DOWN).shift(DOWN * 0.05)
        st_l = lat("Aksum", 20, color=C_AKSUM, weight=BOLD).next_to(st, LEFT, buff=0.08)
        big = stele(1.5).move_to(P["dig"])
        nm = VGroup(am("Aksum · የመንግሥት ከተማ", 30, color=C_AKSUM, weight=BOLD)).move_to(P["ro_name"])
        self.sfx("pop", -10)
        self.play(GrowFromEdge(st, DOWN), FadeIn(st_l), GrowFromEdge(big, DOWN), FadeIn(nm), run_time=c.t(0.12))
        self.ro_col = C_AKSUM
        self.ro_v.set_value(0)
        self.add(self.ro)
        mk = self.ruler.mark(2_000, "Aksum", C_AKSUM, up=0.0)
        mk[1].next_to(mk[0], UP, buff=0.06).align_to(mk[0], LEFT).shift(LEFT * 0.05)
        self.play(self.ro_v.animate.set_value(2_000), FadeIn(mk, shift=DOWN * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ከእነዚህ"))
        # the gap: Aksum is a sliver from 'today'; Herto is 80× further back
        gap_aksum = Line([self.ruler.x(0), self.ruler.y, 0], [self.ruler.x(2_000), self.ruler.y, 0],
                         color=C_AKSUM, stroke_width=14)
        gap_homo = Line([self.ruler.x(2_000), self.ruler.y, 0], [self.ruler.x(160_000), self.ruler.y, 0],
                        color=C_AWASH, stroke_width=10, stroke_opacity=0.85)
        self.play(Create(gap_aksum), run_time=0.3)
        self.play(Create(gap_homo), run_time=c.t(0.14), rate_func=linear)
        x80 = am("×80 ይርቃል", 26, color=C_ACC, weight=BOLD).move_to([self.ruler.x(80_000), self.ruler.y + 0.42, 0])
        self.ro.suspend_updating()
        self.play(FadeOut(self.ro), run_time=0.2)
        c.until(self.at(c, "ልክ እንደ ትናንት"))
        yest = am("ልክ እንደ ትናንት!", 30, color=C_AKSUM, weight=BOLD).move_to(P["ro_val"])
        self.sfx("boing", -10)
        self.play(FadeIn(yest, scale=1.5), FadeIn(x80, shift=UP * 0.2),
                  Flash(mk[0], color=C_AKSUM, line_length=0.2, num_lines=10), run_time=min(0.6, c.left(0.4)))
        self.play(Wiggle(yest), run_time=max(1 / 30, c.left(0.6)))
        self.panel = VGroup(big, nm, yest, x80)
        self.gaps = VGroup(gap_aksum, gap_homo)
        self.aksum_pin = VGroup(st, st_l)

    def beat_afar(self, c):
        self.drop(self.panel, rt=c.t(0.05))
        afar, pin = self.afar, self.pins["herto"]
        self.play(afar.animate.set_fill(opacity=0.6).set_stroke(width=5, opacity=1),
                  Indicate(self.afar_l, color=C_AFAR, scale_factor=1.4), run_time=c.t(0.12))
        c.until(self.at(c, "በአፋር"))
        ring = Circle(radius=0.3, color=C_ACC, stroke_width=5).move_to(pin[0])
        self.play(Create(ring), Indicate(pin, color=C_ACC, scale_factor=1.4), run_time=c.t(0.1))
        row1 = VGroup(lat("Herto", 32, color=C_AWASH, weight=BOLD), MathTex(r"\in", font_size=52, color=INK),
                      lat("Afar region", 32, color=C_AFAR, weight=BOLD)).arrange(RIGHT, buff=0.25)
        row1.move_to(P["panel"] + UP * 1.3)
        self.play(FadeIn(row1, shift=UP * 0.2), run_time=0.4)
        c.until(self.at(c, "ስለዚህ ኤ"))
        note = VGroup(lat("A", 34, color=C_AFAR, weight=BOLD), am("ሙሉ በሙሉ ስህተት አይደለም", 28, color=C_AFAR))
        note.arrange(RIGHT, buff=0.25).next_to(row1, DOWN, buff=0.45)
        box = SurroundingRectangle(note, color=C_AFAR, buff=0.15, corner_radius=0.1)
        self.sfx("pop", -10)
        self.play(FadeIn(VGroup(note, box), scale=1.2), run_time=min(0.6, c.left(0.4)))
        self.wait(max(0, c.left(0.95)))
        self.panel = VGroup(row1, note, box, ring)

    def pair_row(self, items, y, ok):
        def blob():
            b = Polygon(*[np.array([lo - 40.8, la - 12.0, 0]) for lo, la in AFAR], fill_color=C_AFAR, fill_opacity=0.8,
                        stroke_color=C_AFAR, stroke_width=3)
            return b.scale_to_fit_height(0.8)

        def river(col):
            r = VMobject(stroke_color=col, stroke_width=7).set_points_smoothly(
                [UP * 0.4 + LEFT * 0.25, UP * 0.13 + RIGHT * 0.15, DOWN * 0.13 + LEFT * 0.1, DOWN * 0.4 + RIGHT * 0.25])
            return r
        cells = []
        for kind, txt, col in items:
            ic = blob() if kind == "region" else river(col)
            cells.append(VGroup(ic, VGroup(lat(txt, 30, color=col, weight=BOLD),
                                           am("ክልል" if kind == "region" else "ሸለቆ", 24, color=DIM)
                                           ).arrange(DOWN, buff=0.04)).arrange(RIGHT, buff=0.15))
        plus = MathTex("+", font_size=44, color=INK)
        verdict = check_mark(r=0.26) if ok else am("≠ ዓይነት", 28, color=C_AFAR, weight=BOLD)
        g = VGroup(cells[0], plus, cells[1], verdict).arrange(RIGHT, buff=0.3)
        return g.move_to([P["panel"][0], y, 0])

    def beat_pair(self, c):
        self.drop(self.panel, rt=c.t(0.05))
        self.play(self.afar.animate.set_fill(opacity=0.15).set_stroke(width=2, opacity=0.6), run_time=0.3)
        rowA = self.pair_row([("region", "Afar", C_AFAR), ("valley", "Omo", C_OMO)], 2.3, ok=False)
        rowB = self.pair_row([("valley", "Awash", C_AWASH), ("valley", "Omo", C_OMO)], 1.0, ok=True)
        la = lat("A", 30, color=C_AFAR, weight=BOLD).next_to(rowA, LEFT, buff=0.3)
        lb = lat("B", 30, color=C_OK, weight=BOLD).next_to(rowB, LEFT, buff=0.3)
        self.play(FadeIn(VGroup(la, *rowA[:3]), shift=UP * 0.2), run_time=c.t(0.08))
        self.play(FadeIn(rowA[3], scale=1.3), Indicate(self.afar_l, color=C_AFAR), run_time=0.4)
        c.until(self.at(c, "ጥንዶቹ"))
        self.play(FadeIn(VGroup(lb, *rowB[:3]), shift=UP * 0.2), run_time=c.t(0.08))
        self.play(Indicate(self.aw[0], color=C_AWASH, scale_factor=1.0), Indicate(self.om[0], color=C_OMO, scale_factor=1.0),
                  run_time=c.t(0.1))
        self.sfx("ding", -12)
        self.play(FadeIn(rowB[3], scale=0.5), run_time=0.3)
        c.until(self.at(c, "መጽሐፉም"))
        bk = VGroup(Rectangle(width=0.42, height=0.55, fill_color=C_AWASH, fill_opacity=1, stroke_color=INK, stroke_width=2),
                    Line(LEFT * 0.12, RIGHT * 0.12, color=INK, stroke_width=3).shift(UP * 0.1))
        quote = lat("“the Awash and Omo valleys”", 24, color=INK, slant=ITALIC)
        book = VGroup(bk, quote).arrange(RIGHT, buff=0.2).move_to([P["panel"][0], -0.1, 0])
        self.play(FadeIn(book, shift=UP * 0.2), run_time=min(0.5, c.left(0.4)))
        self.wait(max(0, c.left(0.95)))

    # ------------------------------------------------------------------ TikTok: everything on one map
    def beat_tt_map(self, c):
        m = self.build_map()
        self.m = m
        aw = m.river(AWASH, C_AWASH, 5)
        om = m.river(OMO, C_OMO, 5)
        lake = Ellipse(width=0.2, height=0.55, fill_color=C_OMO, fill_opacity=0.9, stroke_width=0).move_to(
            m.ll(36.1, 4.5), aligned_edge=UP)
        self.ruler = Ruler()
        self.readout()
        self.play(DrawBorderThenFill(m.poly), FadeIn(self.ruler), run_time=c.t(0.08))
        self.play(Create(aw), Create(om), FadeIn(lake), run_time=c.t(0.08))
        nm_box = {}
        for key, name, yrs, col, word, side in (("kibish", "Omo Kibish", 195_000, C_OMO, "ኦሞ ኪቢሽ", LEFT),
                                                 ("herto", "Herto · Awash", 160_000, C_AWASH, "ሄርቶ", RIGHT)):
            c.until(self.at(c, word))
            pin = self.site_pin(m, key, col, label=name.split(" · ")[0], side=side, size=20)
            nm = am(name, 34, color=col, weight=BOLD).move_to(P["ro_name"])
            for old in nm_box.values():
                self.remove(old)
            self.ro_col = col
            self.ro_v.set_value(0)
            self.add(self.ro)
            mk = self.ruler.mark(yrs, name.split(" · ")[0].split()[-1], col)
            self.sfx("pop", -10)
            self.play(FadeIn(pin, shift=DOWN * 0.3), FadeIn(nm), self.ro_v.animate.set_value(yrs), FadeIn(mk),
                      run_time=c.t(0.12))
            nm_box[key] = nm
        c.until(self.at(c, "አክሱም"))
        for old in nm_box.values():
            self.remove(old)
        st = stele(0.42).move_to(m.ll(*SITES["aksum"]), aligned_edge=DOWN).shift(DOWN * 0.05)
        nm = am("Aksum", 34, color=C_AKSUM, weight=BOLD).move_to(P["ro_name"])
        self.ro_col = C_AKSUM
        self.ro_v.set_value(0)
        mk = self.ruler.mark(2_000, "Aksum", C_AKSUM)
        mk[1].next_to(mk[0], UP, buff=0.06).align_to(mk[0], LEFT).shift(LEFT * 0.05)
        mk[1].shift(UP * 0.35)
        self.sfx("boing", -10)
        self.play(GrowFromEdge(st, DOWN), FadeIn(nm), self.ro_v.animate.set_value(2_000), FadeIn(mk),
                  run_time=c.t(0.1))
        gap = Line([self.ruler.x(2_000), self.ruler.y, 0], [self.ruler.x(160_000), self.ruler.y, 0],
                   color=C_AWASH, stroke_width=10, stroke_opacity=0.85)
        self.play(Create(gap), Flash(mk[0], color=C_AKSUM, line_length=0.2, num_lines=10), run_time=min(0.8, c.left(0.5)))
        self.play(Wiggle(mk[1]), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = VGroup(skull(0.42), am("Homo ቅሪት → Awash · Omo ሸለቆዎች", 32, color=C_HOMO, weight=BOLD)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(stele(0.32), am("Aksum → የመንግሥት ታሪክ (≈2,000 ዓመት)", 30, color=C_AKSUM)).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "የሰው ዘር"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "አክሱም"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[1], color=C_HOMO, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("Genus Homo",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(self.at(c, "በኢትዮጵያ"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "የጂነስ"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("homo") as c:
            self.clear(c.t(0.06))
            self.beat_homo(c)
        with self.cue("awash") as c:
            self.clear(c.t(0.06))
            self.beat_awash(c)
        with self.cue("herto") as c:
            self.beat_herto(c)
        with self.cue("omo") as c:
            self.beat_omo(c)
        with self.cue("kibish") as c:
            self.beat_kibish(c)
        with self.cue("aksum") as c:
            self.beat_aksum(c)
        with self.cue("afar") as c:
            self.beat_afar(c)
        with self.cue("pair") as c:
            self.beat_pair(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "B", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, {"A": "Afar = ሰፊ region", "C": "Aksum ≈ 2,000 ዓመት ብቻ",
                                    "D": "Aksum የቅሪት ቦታ አይደለም"})
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Awash ሸለቆ → Herto (≈160,000)",
                                "Omo ሸለቆ → Kibish (≈195,000)",
                                "Aksum → ≈2,000 ዓመት ብቻ"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 3, "Punt እና የግብፅ ምንጮች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("Genus Homo",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.16))
            for i, mk in enumerate(("አፋርና", "አዋሽና", "አክሱምና አዋሽ", "አክሱምና መልካ")):
                c.until(self.at(c, mk))
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(self.q_hl if len(self.q_hl) else self.q_stem, color=C_HOMO, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_map") as c:
            self.clear(0.3)
            self.beat_tt_map(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 3", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
