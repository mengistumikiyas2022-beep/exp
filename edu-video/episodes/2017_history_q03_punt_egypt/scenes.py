"""2017 E.C. History · Question 3 — which early Horn-of-Africa state is found in the EGYPTIAN sources? Punt (D).

No key is published for this paper; answer determined independently (see question.md, "Answer check").
What the animation shows:
    * hook: a map of the Red Sea (Egypt north, Horn of Africa south); an Egyptian ship sails south, a "?" waits
      at the Horn and a papyrus holds a cartouche with a "?" — whom did Egypt write about?
    * the trap: Adulis is the famous Red Sea port → A. But who wrote about Adulis?
    * MAP: Egypt + Nile + pyramids (north), the Horn of Africa (south), the Red Sea between; the ship sails
      Mersa Gawasis → the Eritrean coast with a live distance readout (≈1,450 km); "Punt" glows (location approx.)
    * TEMPLE WALL: a carved relief frieze (Deir el-Bahari, Hatshepsut ≈1470 BCE, a live "years ago" counter);
      the returning ships carry incense trees; the lower register is "painted" with incense trees, myrrh, gold, ebony
    * a SCRIBE writes "PUNT" in a cartouche on a papyrus, three dated records (≈2450 / 1470 / 1150 BCE), and
      stamps it "PUNT ✓"
    * SOURCE DETECTIVE table: each option with WHO wrote about it (Adulis ← Greek/Roman traders, Damat ← its own
      inscriptions, Zagwe ← later Ethiopian sources, Punt ← Egyptian records) + a timeline ruler 3000 BCE → 1500 CE
      (Punt ≈2500–1100 BCE, Damat ≈800–400 BCE, Adulis ≈1st c. CE, Zagwe 1137–1270 CE); only Punt sits inside
      the era of the Egyptian Punt voyages
Colours: Egypt/Punt gold, Adulis/Greek blue, Damat/inscriptions orange, Zagwe/later sources violet.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (C_ADU, C_DAM, C_EGY, C_NILE, C_ZAG, CARVE, PAPY, PLACES, ROUTE, ROUTE_KM, WALL,  # noqa: E402
                        RedSeaMap, book_icon, cartouche, column_icon, ebony, glyph_rows, gold, incense_tree, myrrh,
                        papyrus, papyrus_icon, pyramid, ship, stone_icon)

Q = json.loads((HERE / "script.json").read_text())["question"]
C_SEA_LBL = "#F87171"

if PORTRAIT:
    H = dict(title_y=4.85, w=4.5, c=np.array([-0.3, 1.25, 0]), pap=(46.0, 25.0), pap_w=1.9)
    P = dict(map_w=5.0, map_c=np.array([-0.3, 2.3, 0]), ro=np.array([-0.3, -0.95, 0]),
             goods_y=-1.7, row_w=5.8, row_h=1.12, row_x=0.0, top=5.05, name=28, who=24, det=18, icon_dx=2.2)
else:
    H = dict(title_y=3.35, w=4.3, c=np.array([-2.6, -0.3, 0]), pap=None, pap_w=3.6)
    P = dict(map_w=4.7, map_c=np.array([-3.6, -0.1, 0]), panel_x=2.9, ro=np.array([2.9, 0.0, 0]),
             row_w=12.6, row_h=0.9, row_x=0.0, top=3.5, name=34, who=30, det=22, icon_dx=3.8)

# timeline ruler (YouTube): 3000 BCE → 1500 CE, linear
R = dict(x0=-6.2, x1=6.2, y=-2.15, v0=-3000, v1=1500)
SPANS = {"punt": (-2500, -1100), "damat": (-800, -400), "adulis": (1, 100), "zagwe": (1137, 1270)}


class Ruler(VGroup):
    def __init__(self):
        super().__init__()
        y = R["y"]
        self.bar = Line([R["x0"], y, 0], [R["x1"], y, 0], color=DIM, stroke_width=5)
        arrow = Triangle(fill_color=DIM, fill_opacity=1, stroke_width=0).scale(0.09).rotate(-PI / 2).move_to(
            [R["x1"] + 0.08, y, 0])
        self.ticks = VGroup()
        for v, s in ((-3000, "3000 BCE"), (-2000, "2000 BCE"), (-1000, "1000 BCE"), (0, "0"), (1000, "1000 CE")):
            t = Line([self.x(v), y - 0.1, 0], [self.x(v), y + 0.1, 0], color=INK, stroke_width=3)
            self.ticks.add(VGroup(t, lat(s, 18, color=DIM).next_to(t, DOWN, buff=0.1)))
        self.add(self.bar, arrow, self.ticks)

    @staticmethod
    def x(v):
        return R["x0"] + (v - R["v0"]) / (R["v1"] - R["v0"]) * (R["x1"] - R["x0"])

    def band(self, key, name, color):
        a, b = SPANS[key]
        x0, x1 = self.x(a), self.x(b)
        w = max(x1 - x0, 0.14)
        bar = Rectangle(width=w, height=0.24, fill_color=color, fill_opacity=1, stroke_width=0).move_to(
            [(x0 + x1) / 2, R["y"], 0])
        lbl = lat(name, 22, color=color, weight=BOLD).next_to(bar, UP, buff=0.14)
        return VGroup(bar, lbl).set_z_index(5)


def magnifier(s=1.0, color=C_ACC):
    ring = Circle(radius=0.22, stroke_color=color, stroke_width=5, fill_color=BG, fill_opacity=0.3)
    handle = Line(ring.point_at_angle(-PI / 4), ring.point_at_angle(-PI / 4) + np.array([0.2, -0.2, 0]),
                  color=color, stroke_width=8)
    return VGroup(handle, ring).scale(s)


def scribe(s=1.0):
    """seated Egyptian scribe in profile (facing right) holding a reed pen."""
    skin, ink = "#B7794A", "#1F1A14"
    kilt = Polygon([-0.55, -0.9, 0], [0.75, -0.9, 0], [0.6, -0.45, 0], [-0.35, -0.35, 0], fill_color="#F5F5F4",
                   fill_opacity=1, stroke_color=ink, stroke_width=3)
    torso = Polygon([-0.3, -0.38, 0], [0.22, -0.38, 0], [0.18, 0.45, 0], [-0.28, 0.45, 0], fill_color=skin,
                    fill_opacity=1, stroke_color=ink, stroke_width=3)
    head = Circle(radius=0.27, fill_color=skin, fill_opacity=1, stroke_color=ink, stroke_width=3).move_to([0.0, 0.8, 0])
    wig = Polygon([-0.3, 1.02, 0], [0.12, 1.08, 0], [0.12, 0.88, 0], [-0.05, 0.85, 0], [-0.05, 0.5, 0], [-0.36, 0.55, 0],
                  fill_color="#111827", fill_opacity=1, stroke_color=ink, stroke_width=2)
    eye = Dot([0.15, 0.82, 0], radius=0.035, color=ink)
    arm = VMobject(stroke_color=skin, stroke_width=12).set_points_as_corners([[0.05, 0.3, 0], [0.35, -0.1, 0], [0.75, 0.15, 0]])
    arm_o = arm.copy().set_stroke(ink, 15)
    pen = Line([0.68, 0.05, 0], [0.98, 0.45, 0], color="#A16207", stroke_width=4)
    g = VGroup(kilt, torso, arm_o, arm, pen, head, wig, eye)
    g.pen = pen
    return g.scale(s)


def stamp():
    word = lat("PUNT", 46, color=C_BAD, weight=BOLD)
    tick = check_mark(color=C_BAD, r=0.24)
    inner = VGroup(word, tick).arrange(RIGHT, buff=0.22)
    box = RoundedRectangle(corner_radius=0.12, width=inner.width + 0.5, height=inner.height + 0.36,
                           stroke_color=C_BAD, stroke_width=7, fill_opacity=0)
    box2 = box.copy().scale(0.92).set_stroke(width=2.5)
    return VGroup(box, box2, inner.move_to(box)).rotate(0.18)


class Q03(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · History · Q3"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def build_map(self, w, center, labels=False):
        m = RedSeaMap(w).move_to(center)
        self.m = m
        return m

    def egypt_bits(self, m, size=22):
        nile = m.nile(4)
        pyr = VGroup(pyramid(0.32), pyramid(0.24)).arrange(RIGHT, buff=-0.05, aligned_edge=DOWN).move_to(m.ll(30.2, 28.2))
        lbl = am("ግብፅ · Egypt", size, color=C_EGY, weight=BOLD).move_to(m.ll(29.6, 24.2))
        return nile, pyr, lbl

    def sail(self, sh, path, rt, wake=True, tracker=None, rev=False):
        anims = [MoveAlongPath(sh, path, rate_func=linear)]
        trail = None
        if wake:
            trail = DashedVMobject(path.copy().set_stroke(WHITE, 3, opacity=0.8), num_dashes=24)
            anims.append(Create(trail, rate_func=linear))
        if tracker is not None:
            anims.append(tracker.animate(rate_func=linear).set_value(ROUTE_KM))
        self.sfx("whoosh", -14)
        self.play(*anims, run_time=rt)
        return trail

    def punt_glow(self, m, size=26):
        glow = Ellipse(width=m.k * 6.5, height=m.k * 5.0, fill_color=C_EGY, fill_opacity=0.28, stroke_color=C_EGY,
                       stroke_width=3).move_to(m.ll(*PLACES["punt"]))
        lbl = lat("Punt", size, color=C_EGY, weight=BOLD).move_to(m.ll(39.6, 12.4))
        note = am("ቦታው በግምት", size - 8, color="#F5F5F4").next_to(lbl, DOWN, buff=0.06)
        return VGroup(glow, lbl, note).set_z_index(4)

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c):
        title = am("ግብፅ ስለ ማን ጻፈች?", L["title"] - 14, weight=BOLD).move_to([L["cx"], H["title_y"], 0])
        fit(title)
        m = self.build_map(H["w"], H["c"])
        nile, pyr, eg = self.egypt_bits(m, 20)
        sh = ship(0.28).move_to(m.ll(*PLACES["port"]))
        path = m.route()
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(m.sea), DrawBorderThenFill(m.land), run_time=min(0.9, c.t(0.12)))
        self.play(Create(nile), FadeIn(pyr, shift=UP * 0.1), FadeIn(eg), FadeIn(sh, scale=0.5), run_time=c.t(0.08))
        c.until(self.at(c, "ወደ ደቡብ"))
        trail = self.sail(sh, path, c.t(0.3))
        c.until(self.at(c, "ወዴት"))
        q = lat("?", 64, color=C_ACC, weight=BOLD).move_to(m.ll(41.5, 10.6)).set_z_index(6)
        if PORTRAIT:
            p = papyrus(H["pap_w"], H["pap_w"] * 0.62, rows=2, seed=2).move_to(m.ll(*H["pap"]))
        else:
            p = papyrus(H["pap_w"], 2.2, rows=3, seed=2).move_to([3.3, 0.0, 0])
        cq = cartouche(lat("?", 40, color=C_BAD, weight=BOLD), fill=PAPY).move_to(p.sheet)
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.4), FadeIn(VGroup(p, cq), shift=LEFT * 0.3), run_time=min(0.6, c.left(0.4)))
        self.play(Wiggle(q), Wiggle(cq), run_time=max(1 / 30, c.left(0.7)))
        self.hook = VGroup(title, m, nile, pyr, eg, sh, trail, q, p, cq)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, mk in enumerate(("አዱሊስ", "ዳማት", "ዛጉዌ", "ፑንት")):
            c.until(self.at(c, mk))
            self.sfx("pop", -14)
            self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        self.play(A[0].animate.set_stroke(C_ADU, width=5), A[2].animate.set_color(C_ADU), run_time=c.t(0.1))
        chip1 = self.row_chip(0, [ship(0.17), am("ታዋቂ የRed Sea ወደብ", 24, color=C_ADU, weight=BOLD)], color=C_ADU)
        self.sfx("pop", -10)
        self.play(FadeIn(chip1, shift=LEFT * 0.2), run_time=c.t(0.1))
        c.until(self.at(c, "ግን"))
        chip2 = self.row_chip(0, [magnifier(0.8), am("ማን ጻፈው?", 24, color=C_ACC, weight=BOLD)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(ReplacementTransform(chip1, chip2), run_time=c.t(0.1))
        self.play(Wiggle(chip2), Indicate(self.q_hl if len(self.q_hl) else self.q_stem, color=C_EGY, scale_factor=1.15),
                  run_time=max(1 / 30, c.left(0.6)))

    def reset_card(self):
        A = self.opts[0]
        A[0].set_stroke(DIM, width=2.5)
        A[2].set_color(INK)

    # ------------------------------------------------------------------ map lab
    def beat_map(self, c):
        m = self.build_map(P["map_w"], P["map_c"])
        self.play(FadeIn(m.sea), DrawBorderThenFill(m.land), run_time=c.t(0.16))
        c.until(self.at(c, "በሰሜን"))
        nile, pyr, eg = self.egypt_bits(m)
        legend = VGroup(*[VGroup(Dot(radius=0.11, color=col), am(t, 28, color=col, weight=BOLD)).arrange(RIGHT, buff=0.25)
                          for t, col in (("ሰሜን · Egypt", C_EGY), ("ደቡብ · Horn of Africa", C_ACC),
                                         ("መሃል · Red Sea", C_SEA_LBL))]).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        compass = VGroup(Arrow(DOWN * 0.4, UP * 0.4, color=INK, stroke_width=6, buff=0), lat("N", 26, color=INK, weight=BOLD))
        compass[1].next_to(compass[0], UP, buff=0.08)
        panel = VGroup(compass, legend).arrange(DOWN, buff=0.5).move_to([P.get("panel_x", 2.9), 0.3, 0])
        self.legend = panel
        self.sfx("pop", -12)
        self.play(Create(nile), FadeIn(pyr, shift=UP * 0.15), FadeIn(eg, shift=DOWN * 0.15), FadeIn(compass),
                  FadeIn(legend[0], shift=LEFT * 0.2), run_time=c.t(0.14))
        c.until(self.at(c, "በደቡብ"))
        horn = VGroup(am("የአፍሪካ ቀንድ", 22, color=C_ACC, weight=BOLD), lat("Horn of Africa", 18, color=C_ACC)
                      ).arrange(DOWN, buff=0.05).move_to(m.ll(45.6, 6.4))
        arr = Arrow(horn.get_top(), m.ll(44.6, 9.4), buff=0.05, color=C_ACC, stroke_width=4, max_tip_length_to_length_ratio=0.3)
        self.sfx("pop", -12)
        self.play(FadeIn(horn, shift=UP * 0.15), GrowArrow(arr), FadeIn(legend[1], shift=LEFT * 0.2), run_time=c.t(0.12))
        c.until(self.at(c, "ቀይ ባሕር"))
        sea_l = am("ቀይ ባሕር", 20, color=C_SEA_LBL, weight=BOLD).rotate(-1.03).move_to(m.ll(38.4, 20.6))
        sea_en = lat("Red Sea", 20, color=C_SEA_LBL, weight=BOLD).move_to(m.ll(46.5, 21.5))
        link = DashedLine(sea_en.get_left(), m.ll(39.8, 20.4), color=C_SEA_LBL, stroke_width=2, dash_length=0.06)
        self.play(FadeIn(sea_l), FadeIn(sea_en), Create(link), FadeIn(legend[2], shift=LEFT * 0.2),
                  m.sea.animate(rate_func=there_and_back).set_fill("#1E5FA8"), run_time=min(0.9, c.left(0.5)))
        self.map_bits = VGroup(nile, pyr, eg, horn, arr, sea_l, sea_en, link)

    def beat_voyage(self, c):
        m = self.m
        port = Dot(m.ll(*PLACES["port"]), radius=0.06, color=C_EGY).set_z_index(5)
        sh = ship(0.3).move_to(m.ll(*PLACES["port"])).set_z_index(7)
        km = ValueTracker(0)
        ro = self.readout("d", km, "km", decimals=0, color=C_EGY, size=40)
        head = am("የመርከቡ ጉዞ", 30, color=C_EGY, weight=BOLD)
        panel = VGroup(head, ro).arrange(DOWN, buff=0.3).move_to(P["ro"] + UP * 1.2)
        self.drop(self.legend, rt=c.t(0.05))
        self.play(FadeIn(port, scale=0.5), FadeIn(sh, scale=0.5), FadeIn(head), FadeIn(ro), run_time=c.t(0.1))
        c.until(self.at(c, "ወደ ደቡብ"))
        self.trail = self.sail(sh, m.route(), c.t(0.38), tracker=km)
        c.until(self.at(c, "ፑንት"))
        pg = self.punt_glow(m)
        self.sfx("ding", -10)
        self.play(FadeIn(pg[0], scale=0.6), Write(pg[1]), FadeIn(pg[2]), Flash(m.ll(*PLACES["punt"]), color=C_EGY,
                  line_length=0.25, flash_radius=0.5), run_time=min(0.8, c.left(0.6)))
        self.play(Indicate(pg[1], color=C_EGY, scale_factor=1.3), run_time=max(1 / 30, c.left(0.6)))
        self.voy = VGroup(port, sh, pg, panel)

    # ------------------------------------------------------------------ temple relief
    def beat_queen(self, c):
        self.clear(c.t(0.06))
        W, Hh = 12.2, 4.3
        wall = Rectangle(width=W, height=Hh, fill_color=WALL, fill_opacity=1, stroke_color=CARVE, stroke_width=6)
        wall.move_to(DOWN * 0.1)
        border = glyph_rows(W - 0.6, rows=1, s=0.15, seed=5).move_to(wall.get_top() + DOWN * 0.3)
        sep1 = Line(wall.get_left() + RIGHT * 0.2, wall.get_right() + LEFT * 0.2, color=CARVE, stroke_width=4).set_y(
            wall.get_top()[1] - 0.58)
        sep2 = sep1.copy().set_y(wall.get_y() - 0.25)
        head = VGroup(lat("Deir el-Bahari", 30, color=C_EGY, weight=BOLD),
                      am("· የHatshepsut ቤተ መቅደስ", 26, color=INK)).arrange(RIGHT, buff=0.2)
        head.move_to([-2.2, 2.95, 0])
        yrs = ValueTracker(0)
        ro = self.readout("", yrs, "", decimals=0, color=C_EGY, size=38)
        ago = am("ዓመት በፊት", 26, color=C_EGY)
        ago.add_updater(lambda mob: mob.next_to(ro[1], RIGHT, buff=0.15))
        ro.move_to([3.6, 2.95, 0])
        self.sfx("whoosh", -12)
        self.play(FadeIn(wall, scale=0.95), FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.12))
        self.add(ro, ago)
        self.play(LaggedStart(*[FadeIn(g) for g in border[0]], lag_ratio=0.05), Create(sep1), Create(sep2),
                  yrs.animate.set_value(3500), run_time=c.t(0.25))
        c.until(self.at(c, "በቤተ መቅደሷ"))
        ships = VGroup(*[ship(0.78, carved=True).flip(UP) for _ in range(2)]).arrange(RIGHT, buff=1.0)
        ships.move_to([0.9, (sep1.get_y() + sep2.get_y()) / 2 - 0.05, 0])
        self.sfx("pop", -12)
        self.play(LaggedStart(*[DrawBorderThenFill(s) for s in ships], lag_ratio=0.3), run_time=c.t(0.2))
        c.until(self.at(c, "በሥዕል"))
        name = VGroup(*[g for g in glyph_rows(1.0, rows=1, s=0.16, seed=8)[0][:3]]).arrange(RIGHT, buff=0.08)
        cart = cartouche(name, fill=WALL).move_to([4.75, ships.get_y() + 0.15, 0])
        cl = lat("Hatshepsut", 20, color=CARVE, weight=BOLD).next_to(cart, DOWN, buff=0.15)
        self.sfx("ding", -12)
        self.play(FadeIn(cart, scale=0.6), FadeIn(cl), run_time=min(0.6, c.left(0.5)))
        self.wait(max(0, c.left(0.95)))
        self.wall, self.ships, self.seps = wall, ships, (sep1, sep2)

    def beat_cargo(self, c):
        wall, ships = self.wall, self.ships
        trees = VGroup()
        for s in ships:
            base = s[3].get_start()      # foot of the mast = deck
            for dx in (-0.6, 0.6):
                trees.add(incense_tree(0.3).move_to(base + RIGHT * dx, aligned_edge=DOWN))
        y = (self.seps[1].get_y() + wall.get_bottom()[1]) / 2 + 0.2
        items = [("የዕጣን", incense_tree(0.85), "ዕጣን · incense", INCENSE_C),
                 ("ከርቤ", myrrh(1.3), "ከርቤ · myrrh", "#F59E0B"),
                 ("ወርቅና", gold(1.4), "ወርቅ · gold", C_EGY),
                 ("ጥቁር እንጨት", ebony(1.1), "ebony", "#D6D3D1")]
        xs = (-4.3, -1.45, 1.45, 4.3)
        goods = VGroup()
        for (mk, icon, name, col), x in zip(items, xs):
            c.until(self.at(c, mk))
            icon.move_to([x, y, 0])
            lbl = am(name, 24, color=col, weight=BOLD)
            plate = BackgroundRectangle(lbl, color="#1F1A14", fill_opacity=0.85, buff=0.08)
            tag = VGroup(plate, lbl).next_to(icon, DOWN, buff=0.12)
            anims = [FadeIn(icon, scale=0.5, shift=UP * 0.2), FadeIn(tag)]
            if mk == "የዕጣን":
                anims.append(LaggedStart(*[FadeIn(t, scale=0.4) for t in trees], lag_ratio=0.2))
            self.sfx("pop", -12)
            self.play(*anims, run_time=c.t(0.09))
            goods.add(VGroup(icon, tag))
        c.until(self.at(c, "ተመለሱ"))
        home = VGroup(Arrow(RIGHT, LEFT, color=CARVE, stroke_width=6).scale(0.6),
                      lat("Egypt", 26, color=CARVE, weight=BOLD)).arrange(RIGHT, buff=0.12)
        home.next_to(ships, LEFT, buff=0.25).shift(LEFT * 0.9)
        self.play(VGroup(ships, trees).animate.shift(LEFT * 0.9), FadeIn(home, shift=LEFT * 0.3),
                  run_time=min(1.0, c.left(0.6)))
        self.wait(max(0, c.left(0.9)))

    # ------------------------------------------------------------------ the scribe + PUNT stamp
    def beat_scribe(self, c):
        self.clear(c.t(0.06))
        sc = scribe(1.6).move_to([-4.6, -0.4, 0])
        pap = papyrus(6.2, 3.4, rows=4, seed=7).move_to([1.4, 0.55, 0])
        self.play(FadeIn(sc, shift=RIGHT * 0.3), FadeIn(VGroup(pap.sheet, pap[1], pap[2]), scale=0.95), run_time=c.t(0.1))
        self.play(LaggedStart(*[FadeIn(g, scale=0.6) for row in pap.text for g in row], lag_ratio=0.02),
                  Wiggle(sc.pen, scale_value=1.3, n_wiggles=4), run_time=c.t(0.16))
        c.until(self.at(c, "ፑንትን"))
        word = lat("PUNT", 44, color=CARVE, weight=BOLD)
        cart = cartouche(word, color=CARVE, fill=PAPY).move_to(pap.sheet).set_z_index(5)
        self.sfx("pop", -10)
        self.play(FadeIn(cart[0:2], scale=0.6), Write(word), Wiggle(sc.pen, scale_value=1.3), run_time=c.t(0.12))
        c.until(self.at(c, "ከአንድ ሺህ"))
        dates = VGroup(*[VGroup(Dot(radius=0.08, color=C_EGY), lat(t, 22, color=C_EGY, weight=BOLD))
                         .arrange(DOWN, buff=0.1) for t in ("≈ 2450 BCE", "≈ 1470 BCE", "≈ 1150 BCE")])
        dates.arrange(RIGHT, buff=0.8).next_to(pap, DOWN, buff=0.3)
        line = Line(dates[0][0].get_center(), dates[-1][0].get_center(), color=C_EGY, stroke_width=4)
        span = am("ከ1,000 ዓመት በላይ", 24, color=C_EGY, weight=BOLD)
        span.next_to(dates, DOWN, buff=0.12)
        self.play(Create(line), LaggedStart(*[FadeIn(d, shift=UP * 0.15) for d in dates], lag_ratio=0.3), FadeIn(span),
                  run_time=c.t(0.18))
        c.until(self.at(c, "ደጋግመው"))
        st = stamp().move_to(pap.sheet.get_corner(DR) + UL * 0.95).set_z_index(8)
        self.sfx("pop", -4)
        self.play(FadeIn(st, scale=2.4), run_time=0.22, rate_func=rush_into)
        self.play(Flash(st, color=C_BAD, line_length=0.35, num_lines=14, flash_radius=1.1),
                  Wiggle(VGroup(pap, cart), scale_value=1.02, rotation_angle=0.02), run_time=min(0.6, c.left(0.6)))
        self.wait(max(0, c.left(0.95)))

    # ------------------------------------------------------------------ source detective table + ruler
    def table_row(self, i, letter, name, icon, who, det, color):
        W, h = P["row_w"], P["row_h"]
        box = RoundedRectangle(corner_radius=0.12, width=W, height=h, stroke_color=color, stroke_width=3,
                               fill_color=C_CARD, fill_opacity=1)
        nm = lat(f"{letter}  {name}", P["name"], color=color, weight=BOLD)
        icon.scale_to_fit_height(h * 0.72)
        if PORTRAIT:   # narrow: icon on the left, name over the writer (no detail line)
            icon.move_to(box.get_left() + RIGHT * (0.2 + icon.width / 2))
            txt = am(who, P["who"], color=color, weight=BOLD)
            col = VGroup(nm, txt).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            avail = box.get_right()[0] - 0.7 - (icon.get_right()[0] + 0.25)
            if col.width > avail:
                col.scale_to_fit_width(avail)
            col.move_to([icon.get_right()[0] + 0.25 + col.width / 2, box.get_y(), 0])
            row = VGroup(box, nm, icon, txt)
            y = P["top"] - 0.55 - (i + 0.5) * (h + 0.08)
            return row.move_to([P["row_x"], y, 0])
        nm.move_to(box.get_left() + RIGHT * (0.25 + nm.width / 2))
        ix = box.get_left()[0] + P["icon_dx"]
        icon.move_to([ix, box.get_y(), 0])
        txt = VGroup(am(who, P["who"], color=color, weight=BOLD), lat(det, P["det"], color=DIM)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06)
        avail = box.get_right()[0] - 0.75 - (ix + 0.55)
        if txt.width > avail:
            txt.scale_to_fit_width(avail)
        if txt.height > h - 0.1:
            txt.scale_to_fit_height(h - 0.1)
        txt.move_to([ix + 0.55 + txt.width / 2, box.get_y(), 0])
        row = VGroup(box, nm, icon, txt)
        y = P["top"] - 0.55 - (i + 0.5) * (h + 0.08)
        row.move_to([P["row_x"], y, 0])
        return row

    def build_table(self):
        hd = VGroup(magnifier(0.9), am("የምንጭ መርማሪ፦ ማን ጻፈው?", 30, color=C_ACC, weight=BOLD)).arrange(RIGHT, buff=0.25)
        hd.move_to([L["cx"], P["top"] - 0.22, 0])
        self.rows = {
            "A": self.table_row(0, "A", "Adulis", column_icon(), "Greek / Roman ነጋዴዎች", "Periplus · ≈1st c. CE", C_ADU),
            "B": self.table_row(1, "B", "Damat", stone_icon(), "የራሱ inscriptions", "Yeha · ≈800–400 BCE", C_DAM),
            "C": self.table_row(2, "C", "Zagwe", book_icon(), "በኋላ የኢትዮጵያ ምንጮች", "1137–1270 CE · Lalibela", C_ZAG),
            "D": self.table_row(3, "D", "Punt", papyrus_icon(), "የግብፅ መዛግብት" + ("" if PORTRAIT else " (Egyptian records)"),
                                "≈2500–1100 BCE · Hatshepsut", C_EGY),
        }
        return hd

    def show_row(self, c, k, rt):
        row = self.rows[k]
        self.sfx("pop", -12)
        self.play(FadeIn(VGroup(row[0], row[1]), shift=RIGHT * 0.3), self.mag.animate.next_to(row[0], LEFT, buff=0.12),
                  run_time=rt)

    def show_source(self, row, rt):
        self.play(FadeIn(row[2], scale=0.5), FadeIn(row[3], shift=LEFT * 0.2), run_time=rt)

    def add_band(self, key, name, color, rt):
        b = self.ruler.band(key, name, color)
        self.play(GrowFromEdge(b[0], LEFT), FadeIn(b[1], shift=DOWN * 0.15), run_time=rt)
        self.bands[key] = b

    def beat_adulis(self, c):
        self.clear(c.t(0.05))
        hd = self.build_table()
        self.ruler = Ruler()
        self.bands = {}
        self.mag = magnifier(0.8).move_to(hd[0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), FadeIn(self.ruler), run_time=c.t(0.1))
        self.add(self.mag)
        self.show_row(c, "A", c.t(0.08))
        c.until(self.at(c, "የአክሱም"))
        self.add_band("adulis", "Adulis", C_ADU, c.t(0.1))
        c.until(self.at(c, "የጻፉት"))
        self.show_source(self.rows["A"], c.t(0.12))
        self.play(Indicate(self.rows["A"][3], color=C_ADU, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))

    def beat_damat(self, c):
        self.show_row(c, "B", c.t(0.08))
        c.until(self.at(c, "በራሱ"))
        self.show_source(self.rows["B"], c.t(0.12))
        c.until(self.at(c, "በይሐ"))
        self.add_band("damat", "Damat", C_DAM, c.t(0.12))
        self.play(Indicate(self.rows["B"][2], color=C_DAM, scale_factor=1.15), run_time=max(1 / 30, c.left(0.6)))

    def beat_zagwe(self, c):
        self.show_row(c, "C", c.t(0.07))
        c.until(self.at(c, "የመካከለኛው"))
        self.add_band("zagwe", "Zagwe", C_ZAG, c.t(0.12))
        c.until(self.at(c, "የሚታወቀው"))
        self.show_source(self.rows["C"], c.t(0.12))
        self.play(Indicate(self.bands["zagwe"], color=C_ZAG, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    def beat_ruler(self, c):
        row = self.rows["D"]
        self.show_row(c, "D", c.t(0.06))
        self.show_source(row, c.t(0.08))
        c.until(self.at(c, "ፑንት"))
        self.add_band("punt", "Punt", C_EGY, c.t(0.14))
        c.until(self.at(c, "በግብፅ"))
        x0, x1 = Ruler.x(SPANS["punt"][0]), Ruler.x(SPANS["punt"][1])
        era = Rectangle(width=x1 - x0 + 0.2, height=0.78, fill_color=C_EGY, fill_opacity=0.12, stroke_color=C_EGY,
                        stroke_width=2).move_to([(x0 + x1) / 2, R["y"] + 0.2, 0])
        era_l = am("የግብፅ የPunt ጉዞዎች ዘመን", 20, color=C_EGY).next_to(era, UP, buff=0.06)
        self.play(FadeIn(era), FadeIn(era_l, shift=DOWN * 0.1), run_time=c.t(0.12))
        c.until(self.at(c, "እሱ ብቻ"))
        others = [self.bands[k] for k in ("adulis", "damat", "zagwe")] + [self.rows[k] for k in "ABC"]
        ok = check_mark(r=0.22).move_to(row[0].get_right() + LEFT * 0.42).set_z_index(10)
        self.sfx("ding", -8)
        self.play(*[o.animate.set_opacity(0.35) for o in others], FadeIn(ok, scale=0.4),
                  Flash(self.bands["punt"][0], color=C_EGY, line_length=0.25, num_lines=12),
                  run_time=min(0.6, c.left(0.5)))
        self.play(Indicate(self.bands["punt"][1], color=C_EGY, scale_factor=1.3), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ TikTok beats
    def beat_tt_voyage(self, c):
        m = self.build_map(P["map_w"], P["map_c"])
        nile, pyr, eg = self.egypt_bits(m, 20)
        sh = ship(0.3).move_to(m.ll(*PLACES["port"])).set_z_index(7)
        km = ValueTracker(0)
        ro = self.readout("d", km, "km", decimals=0, color=C_EGY, size=36).move_to(P["ro"])
        self.play(FadeIn(m.sea), DrawBorderThenFill(m.land), Create(nile), FadeIn(pyr), FadeIn(eg), FadeIn(sh),
                  FadeIn(ro), run_time=c.t(0.1))
        c.until(self.at(c, "ወደ ደቡብ"))
        path = m.route()
        self.sail(sh, path, c.t(0.24), tracker=km)
        c.until(self.at(c, "ከፑንት"))
        pg = self.punt_glow(m, 24)
        self.sfx("ding", -10)
        self.play(FadeIn(pg[0], scale=0.6), Write(pg[1]), FadeIn(pg[2]), run_time=c.t(0.08))
        goods = VGroup()
        xs = (-2.4, -0.3, 1.8)
        for (mk, icon, name, col), x in zip((("ዕጣን", incense_tree(0.75), "incense", INCENSE_C),
                                             ("ከርቤ", myrrh(1.1), "myrrh", "#F59E0B"),
                                             ("ወርቅ", gold(1.2), "gold", C_EGY)), xs):
            c.until(self.at(c, mk))
            icon.move_to([x, P["goods_y"], 0])
            tag = lat(name, 22, color=col, weight=BOLD).next_to(icon, DOWN, buff=0.08)
            self.sfx("pop", -12)
            self.play(FadeIn(icon, scale=0.4, shift=UP * 0.2), FadeIn(tag), run_time=c.t(0.06))
            goods.add(icon, tag)
        back = path.copy().reverse_direction()       # laden with cargo, home to Egypt
        self.play(MoveAlongPath(sh, back, rate_func=smooth), run_time=max(1 / 30, c.left(0.85)))

    def beat_tt_sources(self, c):
        hd = self.build_table()
        self.mag = magnifier(0.8).move_to(hd[0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=c.t(0.06))
        self.add(self.mag)
        for k, mk in (("A", "አዱሊስን"), ("B", "ዳማት"), ("C", "ዛጉዌ")):
            c.until(self.at(c, mk))
            row = self.rows[k]
            self.sfx("pop", -12)
            self.play(FadeIn(VGroup(row[0], row[1]), shift=RIGHT * 0.3), FadeIn(row[2], scale=0.5), FadeIn(row[3]),
                      self.mag.animate.next_to(row[0], LEFT, buff=0.08), run_time=c.t(0.1))
        c.until(self.at(c, "ዘግይቶ"))
        row = self.rows["D"]
        self.sfx("ding", -10)
        self.play(FadeIn(row, shift=UP * 0.2), *[self.rows[k].animate.set_opacity(0.45) for k in "ABC"],
                  self.mag.animate.next_to(row[0], LEFT, buff=0.08), run_time=min(0.6, c.left(0.5)))
        self.play(Indicate(row[2], color=C_EGY, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    # ------------------------------------------------------------------ cards
    def tip_card(self, c):
        l1 = VGroup(papyrus_icon(0.6), am("Egyptian sources → Punt", 32, color=C_EGY, weight=BOLD)).arrange(RIGHT, buff=0.3)
        l2 = VGroup(column_icon(0.55), am("Greek sources (Periplus) → Adulis", 30, color=C_ADU)).arrange(RIGHT, buff=0.3)
        g = self.card("የፈተና ምክር", [l1, l2])
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        c.until(self.at(c, "የግብፅ ምንጭ"))
        self.play(FadeIn(content[1], shift=UP * 0.2), run_time=0.5)
        c.until(self.at(c, "የግሪክ ምንጭ"))
        self.play(FadeIn(content[2], shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(content[1], color=C_EGY, scale_factor=1.06), run_time=max(1 / 30, c.left(0.6)))


INCENSE_C = "#4ADE80"
VERDICT = {"A": False, "B": False, "C": False, "D": True}
WHY = {"A": "Greek / Roman ምንጭ", "B": "የራሱ inscriptions", "C": "በጣም ዘግይቶ (1137 CE)"}


# =============================================================== YouTube 16:9
class YouTube(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("Egyptian", "sources"))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.05))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.05))
            c.until(self.at(c, "በአፍሪካ"))
            self.play(Write(self.q_stem), run_time=c.t(0.3))
            c.until(self.at(c, "በግብፅ"))
            self.beat_highlight_word(c, frac=0.25)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("map") as c:
            self.clear(c.t(0.06))
            self.beat_map(c)
        with self.cue("voyage") as c:
            self.beat_voyage(c)
        with self.cue("queen") as c:
            self.beat_queen(c)
        with self.cue("cargo") as c:
            self.beat_cargo(c)
        with self.cue("scribe") as c:
            self.beat_scribe(c)
        with self.cue("adulis") as c:
            self.beat_adulis(c)
        with self.cue("damat") as c:
            self.beat_damat(c)
        with self.cue("zagwe") as c:
            self.beat_zagwe(c)
        with self.cue("ruler") as c:
            self.beat_ruler(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.reset_card()
            self.beat_answer(c, "D", VERDICT)
        with self.cue("why") as c:
            self.beat_why_wrong(c, WHY)
        with self.cue("tip") as c:
            self.clear(c.t(0.06))
            self.tip_card(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, ["Punt → Egyptian records",
                                "Adulis → Greek / Roman ምንጮች",
                                "Damat → የራሱ inscriptions"])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 4, "የጥንቷ ቻይና ሥልጣኔ መነሻ")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q03):
    def construct(self):
        with self.cue("hook") as c:
            self.beat_hook(c)
        self.build_question(Q, highlight=("Egyptian", "sources"))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.05))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.04))
            self.play(Write(self.q_stem), run_time=c.t(0.2))
            c.until(self.at(c, "በግብፅ"))
            self.play(Indicate(self.q_hl, color=C_EGY, scale_factor=1.15), run_time=c.t(0.08))
            for i, mk in enumerate(("አዱሊስ", "ዳማት", "ዛጉዌ", "ፑንት")):
                c.until(self.at(c, mk))
                self.sfx("pop", -14)
                self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.3)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_voyage") as c:
            self.clear(0.3)
            self.beat_tt_voyage(c)
        with self.cue("tt_sources") as c:
            self.clear(c.t(0.04))
            self.beat_tt_sources(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "D", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 4", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=c.left(0.6))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
