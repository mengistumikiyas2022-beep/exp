"""2017 E.C. SAT · Question 4 — analogy AUTOMOBILE : GARAGE ; ____ : Hangar  (answer B, Airplane).

Method (builds on Q1–Q3's bridge sentence): "an AUTOMOBILE is parked in a GARAGE" (vehicle : its building), so the blank
is the VEHICLE that is parked in a HANGAR. New visual idea: a "parking map" — a row of buildings (harbour, garage, train
depot) with their own vehicles parked inside, and a big hangar with a "?" in its doorway. Each option is dispatched to
the hangar:
  * TRUCK drives in and is lost in the huge hall — its home is the garage (it matches the FIRST pair, not the hangar)
  * TRAIN rolls out of its depot and hits the buffer stop: there are no rails to the hangar — its home is the depot
  * DECK is just a plank that cannot move at all — it is a ship's floor, not a vehicle; it flies back onto the ship
  * AIRPLANE comes in from the sky, lands, rolls into the hangar and the doors slide shut -> fits.
Colour code: vehicles = orange · buildings = blue · not a vehicle = grey · fits = green · fails = red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)
import voicesync as _vs  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from thumbnails import (airplane, car, depot, garage, hangar, harbour, on_ground, plank, rails, ship,  # noqa: E402
                        train, truck)

Q = json.loads((HERE / "script.json").read_text())["question"]
C_VEH = "#FB923C"      # vehicles: AUTOMOBILE, truck, train, airplane — orange
C_BLD = C_VX           # buildings: GARAGE, HANGAR, DEPOT, HARBOUR — blue
C_NOT = "#94A3B8"      # deck: not a vehicle — grey
C_MATCH = C_VEL        # fits — green
WORDS = {"A": "Train", "B": "Airplane", "C": "Deck", "D": "Truck"}

_vs.SUB_COLOURS += [(r"GARAGE|Hangar|HANGAR|DEPOT|HARBOUR", C_BLD),
                    (r"AUTOMOBILE|Truck|TRUCK|Train|Airplane|vehicle|car|train|ship|airplane", C_VEH), (r"Deck", C_NOT)]

if PORTRAIT:
    M = dict(font=22, banner=4.9, banner2=4.42, gy=-1.15, gh=0.95, hx=-0.55, hs=0.95, ms=0.5,
             mx=dict(harbour=-2.7, garage=-1.25, depot=0.35), rails=(0.98, 1.72), D=(2.3, -1.15), ramp=(1.75, 0.95),
             vs=0.44, ts=0.38, trs=0.39, ss=0.44, ps=0.8, tray_y=-1.95, tw=1.5, own=(-0.55, 0.47), lbl=16,
             big=(-0.3, -1.15, 1.0), card=(-0.3, 2.45))
else:
    M = dict(font=30, banner=3.4, banner2=2.85, gy=-1.55, gh=-1.55, hx=3.9, hs=1.0, ms=0.62,
             mx=dict(harbour=-5.75, garage=-3.7, depot=-1.5), rails=(-0.7, 0.45), D=(1.05, -1.55), ramp=None,
             vs=0.55, ts=0.47, trs=0.48, ss=0.55, ps=0.85, tray_y=-2.42, tw=2.3, own=(-3.6, 1.05), lbl=20,
             big=(2.8, -1.55, 1.25), card=(-3.4, 0.35))


def fit_in(m, w, h):
    if m.width > w:
        m.scale_to_fit_width(w)
    if m.height > h:
        m.scale_to_fit_height(h)
    return m


def tagbox(content, color, fill=BG):
    box = RoundedRectangle(corner_radius=0.12, width=content.width + 0.34, height=content.height + 0.22,
                           stroke_color=color, stroke_width=3, fill_color=fill, fill_opacity=0.95)
    return VGroup(box, content.move_to(box)).set_z_index(6)


def word_tile(letter, word, w=2.0):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=0.56, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=DIM, stroke_width=2.5)
    t = VGroup(lat(letter, 22, color=C_ACCENT, weight=BOLD), lat(word, 22, weight=BOLD)).arrange(RIGHT, buff=0.14)
    if t.width > w - 0.18:
        t.scale_to_fit_width(w - 0.18)
    g = VGroup(box, t.move_to(box))
    g.box, g.word = box, t[1]
    return g


def closed_shape(b, which):
    """closed door(s) of a building `b`, laid exactly over its dark opening (follows any move/scale of b)."""
    t = getattr(b, which).copy()
    t.stretch_to_fit_width(b.hole.width).stretch_to_fit_height(b.hole.height).move_to(b.hole)
    return t


def at_bottom(m, p):
    """centre position that puts m's bottom-centre at point p."""
    p = np.array(list(p) + [0.0] * (3 - len(p)), dtype=float)
    return p + (m.get_center() - m.get_bottom())


class Q04(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q4"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ motion helpers
    def drive(self, mob, pts, smooth=False):
        """MoveAlongPath that puts the vehicle's bottom-centre through each point of `pts`."""
        path_pts = [mob.get_center()] + [at_bottom(mob, p) for p in pts]
        path = VMobject()
        if smooth:
            path.set_points_smoothly(path_pts)
        else:
            path.set_points_as_corners(path_pts)
        return MoveAlongPath(mob, path, rate_func=rate_functions.smooth)

    def to_hangar_pts(self):
        """road from the dispatch point to the hangar floor (portrait: up the ramp first)."""
        H = (M["hx"], M["gh"])
        return [M["ramp"], H] if M["ramp"] else [H]

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        if PORTRAIT:
            g1, g2, xs, cy, cx = 2.55, 0.45, (-2.2, -0.65, 1.0), -1.55, (-1.75, 1.35)
            cs, gs, hs, ts, ps, size = 0.8, 0.7, 0.5, 0.65, 0.6, 30
        else:
            g1, g2, xs, cy, cx = 0.55, -1.7, (-5.2, -3.5, -1.5), -0.95, (2.4, 5.3)
            cs, gs, hs, ts, ps, size = 1.0, 0.8, 0.55, 0.8, 0.75, 46
        title = lat("AUTOMOBILE : GARAGE  =  ? : HANGAR", size, weight=BOLD,
                    t2c={"AUTOMOBILE": C_VEH, "GARAGE": C_BLD, "HANGAR": C_BLD, "?": C_VEH})
        fit(title)
        title.move_to(L["cx"] * RIGHT + UP * (4.85 if PORTRAIT else 3.25))
        ca = on_ground(car(cs), xs[0], g1)
        ga = on_ground(garage(gs, door_open=True), xs[2], g1)
        hg = on_ground(hangar(hs), xs[2], g2)
        q = lat("?", 96 if not PORTRAIT else 80, color=C_VEH, weight=BOLD).move_to([xs[0], g2 + 0.6, 0])
        cols = VGroup(*[lat(":", 72, weight=BOLD).move_to([xs[1], y + 0.55, 0]) for y in (g1, g2)])
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(ga, shift=UP * 0.2), FadeIn(cols),
                  FadeIn(ca, shift=RIGHT * 0.5), run_time=c.t(0.12 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(q, scale=0.4), FadeIn(hg, shift=UP * 0.3), run_time=c.t(0.1 * f))
        tr = on_ground(truck(ts), cx[0], cy).set_z_index(3)
        ap = on_ground(airplane(ps), cx[1], cy)
        lt = lat("Truck?", 26 if PORTRAIT else 30, color=C_VEH, weight=BOLD).next_to(tr, UP, buff=0.15)
        la = lat("Airplane?", 26 if PORTRAIT else 30, color=C_VEH, weight=BOLD).next_to(ap, UP, buff=0.15)
        la.set_y(lt.get_y())
        self.hook = VGroup(title, ca, ga, hg, q, cols)
        self.hook_parts = dict(tr=tr, ap=ap, q=q, ca=ca, lt=lt, g2=g2, x0=xs[0])
        if f < 1.0:
            self.play(FadeIn(tr, shift=UP * 0.2), FadeIn(lt), FadeIn(ap, shift=UP * 0.2), FadeIn(la), run_time=0.4)
        else:
            c.until(self.at(c, "ትራክ"))
            self.sfx("pop", -10)
            self.play(FadeIn(tr, shift=RIGHT * 0.4), FadeIn(lt), run_time=0.4)
            c.until(self.at(c, "ኤርፕሌን"))
            self.sfx("whoosh", -12)
            self.play(FadeIn(ap, shift=DOWN * 0.4 + RIGHT * 0.4), FadeIn(la), run_time=0.45)
            self.play(Wiggle(q, scale_value=1.3), run_time=c.left(0.6))
        self.hook.add(tr, ap, lt, la)

    def beat_hook2(self, c, quick=False):
        """the truck drives over and fills the blank: it looks like the car — that is the trap."""
        P = self.hook_parts
        tr, q, ca = P["tr"], P["q"], P["ca"]
        rt = 0.9 if quick else c.t(0.25)
        self.play(self.drive(tr, [(P["x0"], P["g2"])]), FadeOut(P["lt"]), q.animate.set_opacity(0), run_time=rt)
        self.remove(q)
        eq = lat("≈", 64, color=C_VEH, weight=BOLD).move_to((ca.get_bottom() + tr.get_top()) / 2)
        ok = check_mark(r=0.15).next_to(eq, RIGHT, buff=0.2)
        self.sfx("pop", -12)
        self.play(FadeIn(eq, scale=0.5), FadeIn(ok, scale=0.5), Indicate(ca, color=C_VEH, scale_factor=1.08), run_time=0.45)
        c.until(self.at(c, "ወጥመዱ"))
        ring = SurroundingRectangle(VGroup(tr, eq), color=C_BAD, buff=0.12, corner_radius=0.15, stroke_width=5)
        stamp = am("ወጥመድ!", 40 if PORTRAIT else 48, color=C_BAD, weight=BOLD).rotate(0.1)
        stamp.next_to(ring, DOWN, buff=0.12)
        self.sfx("boing", -10)
        self.play(Create(ring), FadeIn(stamp, scale=1.6), run_time=0.45)
        self.play(Wiggle(stamp), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(eq, ok, ring, stamp)

    # ------------------------------------------------------------------ question card
    def beat_opts(self, c):
        for i, (row, mk) in enumerate(zip(self.opts, ("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣"))):
            c.until(self.at(c, mk) if i else 0)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=0.3)
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        D = self.opts[3]
        self.play(D[0].animate.set_stroke(C_ACC, width=5), D[2].animate.set_color(C_ACC), run_time=0.4)
        c.until(self.at(c, "ትራክ፣"))
        chip = self.row_chip(3, [truck(0.3), lat("≈", 30, color=C_VEH, weight=BOLD), car(0.32),
                                 lat("→ GARAGE", 22, color=C_BLD, weight=BOLD), check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = lat("HANGAR ?", 30, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), chip[1][-1].animate.set_opacity(0.25), run_time=0.4)
        self.play(Wiggle(q), Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=max(0.3, c.left(0.6)))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not what LOOKS LIKE a car — what PARKS in a HANGAR", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ bridge lines
    def build_lines(self):
        self.t1, self.t2 = "AUTOMOBILE is parked in a GARAGE", "____ is parked in a HANGAR"
        self.line1 = fit(lat(self.t1, M["font"], weight=BOLD, t2c={"AUTOMOBILE": C_VEH, "GARAGE": C_BLD})).move_to(
            L["cx"] * RIGHT + UP * M["banner"])
        self.line2 = self.l2()

    def l2(self, word=None, color=C_VEH):
        t = self.t2.replace("____", word) if word else self.t2
        cmap = {"HANGAR": C_BLD, "____": C_VEH}
        if word:
            cmap[word] = color
        return fit(lat(t, M["font"], weight=BOLD, t2c=cmap)).move_to(L["cx"] * RIGHT + UP * M["banner2"])

    def set_l2(self, word=None, color=C_VEH, rt=0.45, src=None):
        new = self.l2(word, color)
        anims = [FadeTransform(self.line2, new)]
        ghost = None
        if src is not None and word:
            ghost = src.copy()
            tgt = find_word(new, word)
            self.add(ghost)
            anims.append(ghost.animate.move_to(tgt if tgt is not None else new).set_opacity(0))
        self.play(*anims, run_time=rt)
        if ghost is not None:
            self.remove(ghost)
        self.line2 = new
        return new

    # ------------------------------------------------------------------ the garage and the bridge sentence
    def beat_garage(self, c):
        self.build_lines()
        gx, gy, gs = M["big"]
        G = on_ground(garage(gs, door_open=True), gx, gy)
        G.door.set_z_index(5)
        ground = Line([-config.frame_width / 2, gy, 0], [config.frame_width / 2, gy, 0], stroke_color="#334155", stroke_width=4)
        ca = on_ground(car(gs * 0.8), -config.frame_width / 2 - 1.2, gy).set_z_index(3)
        self.add(ca)
        start_x = gx - (4.7 if not PORTRAIT else 2.2)
        self.play(FadeIn(G, shift=UP * 0.2), Create(ground), self.drive(ca, [(start_x, gy)]), run_time=c.t(0.18))
        lab = VGroup(lat("AUTOMOBILE", 32, color=C_VEH, weight=BOLD), am("= መኪና", 28, color=INK)).arrange(RIGHT, buff=0.15)
        lab.next_to(ca, UP, buff=0.3)
        if PORTRAIT:
            lab.set_x(L["cx"])
        c.until(self.at(c, "ኦቶሞቢል"))
        self.sfx("pop", -10)
        self.play(FadeIn(lab, shift=DOWN * 0.2), Indicate(ca, color=C_VEH, scale_factor=1.1), run_time=0.5)
        c.until(self.at(c, "ወደ ጋራዥ"))
        glab = lat("GARAGE", 34, color=C_BLD, weight=BOLD).next_to(G, UP, buff=0.2)
        self.play(self.drive(ca, [(gx, gy)]), FadeOut(lab), FadeIn(glab, shift=DOWN * 0.2), run_time=1.0)
        c.until(self.at(c, "በሩም"))
        self.sfx("thud", -8)
        self.play(Transform(G.door, closed_shape(G, "door_closed")), run_time=0.6)
        self.play(Indicate(glab, color=C_BLD, scale_factor=1.15), run_time=max(0.3, c.left(0.6)))
        self.big = dict(G=G, car=ca, ground=ground, glab=glab)

    def beat_bridge(self, c):
        c.until(self.at(c, "ጋራዥ፣"))
        self.sfx("whoosh", -12)
        self.play(Write(self.line1), run_time=c.t(0.22))
        f = 40 if not PORTRAIT else 30
        cells = [[lat("AUTOMOBILE", f, color=C_VEH, weight=BOLD), lat(":", f, weight=BOLD), lat("GARAGE", f, color=C_BLD, weight=BOLD)],
                 [lat("_____", f, color=C_VEH, weight=BOLD), lat(":", f, weight=BOLD), lat("HANGAR", f, color=C_BLD, weight=BOLD)]]
        grid = VGroup(*[m for row in cells for m in row]).arrange_in_grid(2, 3, buff=(0.35, 0.75))
        tags = VGroup()
        for row in cells:
            for k, (m, txt, col) in enumerate(((row[0], "vehicle", C_VEH), (row[2], "building", C_BLD))):
                t = lat(txt + (" ?" if (row is cells[1] and k == 0) else ""), 22 if PORTRAIT else 24, color=col)
                tags.add(t.next_to(m, DOWN, buff=0.1))
        card = VGroup(grid, tags)
        box = SurroundingRectangle(card, buff=0.3, corner_radius=0.18, color=DIM, stroke_width=2.5, fill_color=C_PANEL,
                                   fill_opacity=1)
        panel = VGroup(box, card).move_to([M["card"][0], M["card"][1], 0])
        fit_in(panel, L["max_w"] if PORTRAIT else 6.2, 3.0)
        c.until(self.at(c, "መጀመሪያ"))
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.9), FadeIn(grid, shift=UP * 0.2), run_time=0.5)
        self.play(LaggedStart(FadeIn(tags[0], shift=UP * 0.15), FadeIn(tags[2], shift=UP * 0.15), lag_ratio=0.4), run_time=0.5)
        c.until(self.at(c, "ቀጥሎ"))
        self.play(LaggedStart(FadeIn(tags[1], shift=UP * 0.15), FadeIn(tags[3], shift=UP * 0.15), lag_ratio=0.4), run_time=0.5)
        self.play(Indicate(tags[2], color=C_VEH, scale_factor=1.3), Indicate(cells[1][0], color=C_VEH, scale_factor=1.2),
                  run_time=max(0.3, c.left(0.7)))
        self.pair_panel = panel

    # ------------------------------------------------------------------ the parking map
    def build_map(self):
        gy, ms = M["gy"], M["ms"]
        mx = M["mx"]
        hb = on_ground(harbour(ms), mx["harbour"], gy)
        ga = on_ground(garage(ms, door_open=True), mx["garage"], gy)
        de = on_ground(depot(ms), mx["depot"], gy)
        rl = rails(M["rails"][0], M["rails"][1], gy, s=ms / 0.62)
        hg = on_ground(hangar(M["hs"]), M["hx"], M["gh"])
        hg.doors.set_z_index(5)
        ga.door.set_z_index(5)
        sh = on_ground(ship(M["ss"]), hb.water.get_x() + 0.05, hb.water.get_top()[1] - 0.12).set_z_index(3)
        ca = on_ground(car(M["vs"]), ga.hole.get_x(), gy).set_z_index(3)
        tn = on_ground(train(M["trs"]), de.hole.get_x(), gy).set_z_index(3)
        hq = lat("?", 80 if not PORTRAIT else 64, color=C_VEH, weight=BOLD).move_to(hg.hole).set_z_index(4)
        lbl = {k: lat(n, M["lbl"], color=C_BLD, weight=BOLD).next_to(b, UP, buff=0.08)
               for k, n, b in (("harbour", "HARBOUR", hb), ("garage", "GARAGE", ga), ("depot", "DEPOT", de))}
        if PORTRAIT:
            ground = VGroup(Line([-3.7, gy, 0], [2.95, gy, 0]), Line([-2.85, M["gh"], 0], [M["ramp"][0], M["gh"], 0]),
                            Line([M["D"][0] + 0.45, gy, 0], M["ramp"] + (0,))).set_stroke("#334155", 4)
        else:
            ground = Line([-config.frame_width / 2, gy, 0], [config.frame_width / 2, gy, 0], stroke_color="#334155",
                          stroke_width=4)
        self.mp = dict(hb=hb, ga=ga, de=de, rl=rl, hg=hg, sh=sh, ca=ca, tn=tn, hq=hq, lbl=lbl, ground=ground)
        return self.mp

    def beat_map(self, c):
        P = self.build_map()
        B = self.big
        self.play(FadeOut(self.pair_panel), FadeOut(B["glab"]), ReplacementTransform(B["G"], P["ga"]),
                  ReplacementTransform(B["car"], P["ca"]), ReplacementTransform(B["ground"], P["ground"]), run_time=c.t(0.12))
        c.until(self.at(c, "መኪና ጋራዥ"))
        self.sfx("pop", -12)
        self.play(FadeIn(P["lbl"]["garage"], shift=DOWN * 0.15), Indicate(P["ca"], color=C_VEH, scale_factor=1.2), run_time=0.5)
        c.until(self.at(c, "ባቡር"))
        tn = P["tn"]
        home = tn.get_center()
        tn.move_to(at_bottom(tn, (M["rails"][1] - tn.width / 2 - 0.05, M["gy"])))
        self.play(FadeIn(P["de"], shift=UP * 0.2), FadeIn(P["rl"]), FadeIn(tn), run_time=0.4)
        self.play(tn.animate.move_to(home), FadeIn(P["lbl"]["depot"], shift=DOWN * 0.15), run_time=0.8)
        c.until(self.at(c, "መርከብ"))
        sh = P["sh"]
        dock = sh.get_center()
        sh.shift(LEFT * (sh.get_right()[0] + config.frame_width / 2 + 0.2))
        self.play(FadeIn(P["hb"], shift=UP * 0.2), run_time=0.35)
        self.play(sh.animate(rate_func=rate_functions.ease_out_cubic).move_to(dock), FadeIn(P["lbl"]["harbour"], shift=DOWN * 0.15),
                  run_time=0.9)
        self.play(LaggedStart(*[Indicate(P["lbl"][k], color=C_BLD, scale_factor=1.2) for k in ("harbour", "garage", "depot")],
                              lag_ratio=0.25), run_time=max(0.3, c.left(0.6)))

    def beat_dispatch(self, c):
        P = self.mp
        self.sfx("whoosh", -10)
        self.play(FadeIn(P["hg"], shift=UP * 0.3), run_time=c.t(0.12))
        self.sfx("pop", -10)
        self.play(FadeIn(P["hq"], scale=0.4), run_time=0.35)
        self.play(Wiggle(P["hq"], scale_value=1.3), run_time=0.6)
        c.until(self.at(c, "እስኪ"))
        self.build_tray()
        self.play(Write(self.line2), run_time=c.t(0.15))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.2), run_time=0.7)
        self.play(Indicate(P["hg"].sign, color=C_BLD, scale_factor=1.2), run_time=max(1 / 30, c.left(0.6)))

    def build_tray(self):
        self.tray = VGroup(*[word_tile(L_, w, M["tw"]) for L_, w in WORDS.items()]).arrange(RIGHT, buff=0.1 if PORTRAIT else 0.2)
        fit(self.tray)
        self.tray.move_to(L["cx"] * RIGHT + UP * M["tray_y"])

    # ------------------------------------------------------------------ dispatching the options
    def pick(self, letter, rt=0.4):
        i = "ABCD".index(letter)
        t = self.tray[i]
        self.sfx("pop", -12)
        self.play(t.box.animate.set_stroke(C_ACC, width=4), run_time=0.2)
        self.set_l2(WORDS[letter].upper(), C_ACC, rt=rt, src=t.word)

    def own_tag_at(self, content, color):
        tag = tagbox(content, color)
        fit_in(tag, 6.2 if not PORTRAIT else 5.6, 0.75 if not PORTRAIT else 0.5)
        return tag.move_to([M["own"][0], M["own"][1], 0])

    def tray_x(self, letter, ok=False):
        i = "ABCD".index(letter)
        m = (check_mark if ok else x_mark)(r=0.14 if PORTRAIT else 0.17)
        return m.move_to(self.tray[i].get_corner(UR) + LEFT * 0.12)

    def fail(self, letter, rt=0.35, k=1.0):
        i = "ABCD".index(letter)
        new = self.l2(WORDS[letter].upper(), C_BAD)
        x = x_mark(r=0.16 if not PORTRAIT else 0.13).next_to(new, RIGHT, buff=0.15)
        self.sfx("boing", -10)
        self.play(FadeTransform(self.line2, new), FadeIn(x, scale=0.5), run_time=rt * k)
        self.line2 = new
        self.play(Wiggle(new), run_time=0.3 * k)
        self.play(self.tray[i].animate.set_opacity(0.45), self.tray[i].box.animate.set_stroke(DIM, width=2.5),
                  FadeIn(self.tray_x(letter), scale=0.5), FadeOut(x), run_time=0.3 * k)
        self.set_l2(None, rt=0.3 * k)

    def quick_fail(self, letter):
        i = "ABCD".index(letter)
        self.sfx("boing", -10)
        self.play(self.tray[i].animate.set_opacity(0.45), FadeIn(self.tray_x(letter), scale=0.5), run_time=0.3)

    def home_arrow(self, src, dst, color=C_BLD):
        a = CurvedArrow(src.get_top() + UP * 0.1, dst.get_top() + UP * 0.12, angle=0.9 if dst.get_x() < src.get_x() else -0.9,
                        color=color, stroke_width=5, tip_length=0.22)
        return a.set_z_index(6)

    def beat_tryD(self, c, quick=False):
        """the truck drives into the hangar and is lost in it: its home is the garage (the FIRST pair)."""
        P = self.mp
        if not quick:
            self.pick("D", rt=0.35)
        tk = on_ground(truck(M["ts"]), M["D"][0], M["D"][1]).set_z_index(3)
        self.sfx("pop", -12)
        self.play(FadeIn(tk, scale=0.5), run_time=0.35 if not quick else 0.25)
        ok = VGroup(lat("vehicle", 22, color=C_VEH, weight=BOLD), check_mark(r=0.12)).arrange(RIGHT, buff=0.1)
        ok.next_to(tk, UP, buff=0.12).set_z_index(6)
        if not quick:
            self.play(FadeIn(ok, shift=DOWN * 0.15), run_time=0.3)
            c.until(self.at(c, "ግን"))
        self.play(self.drive(tk, self.to_hangar_pts()), FadeOut(P["hq"]), FadeOut(ok), run_time=1.0 if not quick else 0.6)
        lost = am("ጠፍቶ ቀረ!", 26 if not PORTRAIT else 22, color=C_BAD, weight=BOLD).next_to(tk, UP, buff=0.25).set_z_index(6)
        hall = SurroundingRectangle(P["hg"].hole, color=C_BAD, buff=0.03, stroke_width=4)
        self.sfx("boing", -12)
        if not quick:
            self.play(FadeIn(lost, scale=1.4), Create(hall), tk.animate.scale(0.92), run_time=0.45)
            self.play(Wiggle(tk, scale_value=1.15), run_time=0.45)
            c.until(self.at(c, "ቤቱ፣"))
        else:
            self.play(FadeIn(lost, scale=1.4), Create(hall), run_time=0.3)
        k = 1.0 if quick else min(1.0, max(0.3, c.left(0.9) / 3.1))
        arr = self.home_arrow(tk, P["ga"])
        tag = self.own_tag_at(VGroup(lat("TRUCK", 24, color=C_VEH, weight=BOLD), lat("→", 26, color=INK),
                                     lat("GARAGE", 24, color=C_BLD, weight=BOLD), am("(እንደ መኪና)", 22, color=INK)
                                     ).arrange(RIGHT, buff=0.14), C_BLD)
        self.sfx("whoosh", -12)
        self.play(Create(arr), FadeIn(tag, shift=LEFT * 0.2) if not quick else Wait(0.01),
                  Indicate(P["ga"], color=C_BLD, scale_factor=1.12), run_time=0.6 * k if not quick else 0.45)
        if not quick:
            self.play(Flash(P["lbl"]["garage"], color=C_MATCH, line_length=0.2), run_time=0.35 * k)
        if quick:
            self.quick_fail("D")
            self.drop(tk, lost, hall, arr, rt=0.15)
        else:
            self.fail("D", rt=0.35, k=k)
            self.drop(tk, lost, hall, arr, tag, rt=0.3 * k)
        self.play(FadeIn(P["hq"], scale=0.5), run_time=0.25 * k if not quick else 0.15)
        if not quick:
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_tryA(self, c, quick=False):
        """the train rolls out of its depot toward the hangar and hits the buffer stop: no rails go there."""
        P = self.mp
        tn = P["tn"]
        if not quick:
            self.pick("A", rt=c.t(0.05))
            c.until(self.at(c, "ባቡር"))
        home = tn.get_center()
        stop_x = M["rails"][1] - 0.02
        tgt = at_bottom(tn, (stop_x - tn.width / 2, M["gy"]))
        self.play(tn.animate(rate_func=rate_functions.rush_into).move_to(tgt), run_time=1.0 if not quick else 0.6)
        self.sfx("boing", -8)
        self.play(tn.animate(rate_func=there_and_back).shift(LEFT * 0.12), Wiggle(P["rl"].stop, scale_value=1.4),
                  run_time=0.4 if not quick else 0.3)
        if not quick:
            c.until(self.at(c, "ወደ ሃንጋር"))
        a = P["rl"].stop.get_right() + RIGHT * 0.05
        b = np.array([P["hg"].hole.get_left()[0] if not PORTRAIT else M["ramp"][0], M["gh"] + 0.02, 0])
        if PORTRAIT:   # the hangar is up the ramp: the missing rails would have to climb it
            gap = DashedLine(a + UP * 0.02, b, color=C_BAD, stroke_width=5, dash_length=0.12)
        else:
            gap = DashedLine(a + UP * 0.02, b, color=C_BAD, stroke_width=5, dash_length=0.12)
        nor = am("ሀዲድ የለም!", 24 if not PORTRAIT else 20, color=C_BAD, weight=BOLD).next_to(gap, UP, buff=0.18).set_z_index(6)
        if PORTRAIT:
            nor.next_to(gap, RIGHT, buff=0.05).shift(LEFT * 0.4 + UP * 0.25)
        xm = x_mark(r=0.13).move_to(gap.get_center()).set_z_index(6)
        self.play(Create(gap), FadeIn(nor, scale=1.3), FadeIn(xm, scale=0.5), run_time=0.5 if not quick else 0.35)
        if not quick:
            self.play(Wiggle(nor), run_time=0.45)
            c.until(self.at(c, "ቤቱ"))
        k = 1.0 if quick else min(1.0, max(0.3, c.left(0.9) / 2.7))
        tag = self.own_tag_at(VGroup(lat("TRAIN", 24, color=C_VEH, weight=BOLD), lat("→", 26, color=INK),
                                     lat("DEPOT", 24, color=C_BLD, weight=BOLD), am("(በሀዲድ ብቻ)", 22, color=INK)
                                     ).arrange(RIGHT, buff=0.14), C_BLD)
        self.play(tn.animate.move_to(home), FadeIn(tag, shift=LEFT * 0.2) if not quick else Wait(0.01),
                  Flash(P["lbl"]["depot"], color=C_MATCH, line_length=0.2), run_time=0.6 * k if not quick else 0.35)
        if quick:
            self.quick_fail("A")
            self.drop(gap, nor, xm, rt=0.15)
        else:
            self.fail("A", rt=0.35, k=k)
            self.drop(gap, nor, xm, tag, rt=0.3 * k)
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_tryC(self, c, quick=False):
        """'deck' is just a plank: it cannot move. It is the floor of a ship, and it flies back onto the ship."""
        P = self.mp
        if not quick:
            self.pick("C", rt=c.t(0.05))
        pl = on_ground(plank(M["ms"] * 1.1), M["D"][0], M["D"][1] + 0.02).set_z_index(3)
        self.sfx("pop", -12)
        self.play(FadeIn(pl, scale=0.5), run_time=0.3)
        # dispatched … but nothing happens: no wheels, no engine
        self.play(pl.animate(rate_func=there_and_back).shift(RIGHT * 0.08), run_time=0.35 if not quick else 0.25)
        q = lat("?", 40, color=C_NOT, weight=BOLD).next_to(pl, UP, buff=0.12).set_z_index(6)
        self.play(FadeIn(q, scale=0.4), run_time=0.25)
        if not quick:
            c.until(self.at(c, "የመርከብ"))
        deck = P["sh"].deck
        tag = self.own_tag_at(VGroup(lat("DECK", 24, color=C_NOT, weight=BOLD), lat("=", 26, color=INK),
                                     am("የመርከብ ወለል", 22, color=INK), lat("· a ship's floor", 22, color=C_NOT)
                                     ).arrange(RIGHT, buff=0.14), C_NOT)
        if not quick:
            self.play(FadeIn(tag, shift=LEFT * 0.2), Indicate(deck, color=C_ACC, scale_factor=1.3), run_time=0.6)
            c.until(self.at(c, "ተሽከርካሪ"))
            nv = VGroup(lat("vehicle", 22, color=C_NOT, weight=BOLD), x_mark(r=0.12)).arrange(RIGHT, buff=0.1)
            nv.next_to(pl, UP, buff=0.12).set_z_index(6)
            self.sfx("boing", -12)
            self.play(FadeOut(q), FadeIn(nv, scale=1.3), Wiggle(pl), run_time=0.5)
            c.until(self.at(c, "ሳንቃ"))
        else:
            nv = VGroup()
        k = 1.0 if quick else min(1.0, max(0.3, c.left(0.95) / 2.5))
        # back where it belongs: the plank flies home and becomes the ship's floor
        tgt = pl.copy().stretch_to_fit_width(deck.width).stretch_to_fit_height(deck.height).move_to(deck)
        self.play(Transform(pl, tgt, path_arc=-1.2 if not PORTRAIT else -0.8), FadeOut(q), FadeOut(nv),
                  run_time=0.7 * k if not quick else 0.45)
        if not quick:
            self.play(Flash(deck, color=C_MATCH, line_length=0.18, num_lines=10), run_time=0.3 * k)
        if quick:
            self.quick_fail("C")
            self.drop(pl, rt=0.1)
        else:
            self.fail("C", rt=0.3, k=k)
            self.drop(pl, tag, rt=0.25 * k)
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_tryB(self, c, quick=False):
        """the airplane flies in, lands, rolls into the hangar and the doors slide shut: it fits."""
        P = self.mp
        hg = P["hg"]
        if not quick:
            self.pick("B", rt=0.3)
            c.until(self.at(c, "ከሰማይ"))
        ap = airplane(M["ps"]).set_z_index(3)
        if PORTRAIT:   # comes in from the right, facing left, and lands at the top of the ramp
            ap.flip(UP)
            on_ground(ap, 5.6, M["gh"] + 2.6)
            pts = [(3.6, M["gh"] + 1.2), (2.1, M["gh"] + 0.15), (1.6, M["gh"])]
        else:
            on_ground(ap, -config.frame_width / 2 - 2.0, M["gy"] + 3.0)
            pts = [(-3.2, M["gy"] + 1.9), (-0.4, M["gy"] + 0.35), (0.9, M["gy"])]
        self.add(ap)
        self.sfx("whoosh", -8)
        self.play(self.drive(ap, pts, smooth=True), run_time=1.5 if not quick else 0.75)
        if not quick:
            c.until(self.at(c, "ወደ ሃንጋር"))
        self.play(self.drive(ap, [(M["hx"], M["gh"])]), FadeOut(P["hq"]), run_time=0.9 if not quick else 0.4)
        if not quick:
            c.until(self.at(c, "በሩም"))
        self.sfx("thud", -8)
        self.play(Transform(hg.doors, closed_shape(hg, "doors_closed")), run_time=0.6 if not quick else 0.3)
        if not quick:
            c.until(self.at(c, "ገጠመ"))
        new = self.l2("AIRPLANE", C_MATCH)
        chk = check_mark(r=0.17 if not PORTRAIT else 0.13).next_to(new, RIGHT, buff=0.15)
        glow = SurroundingRectangle(hg, color=C_MATCH, buff=0.1, corner_radius=0.2, stroke_width=5)
        self.sfx("ding", -8)
        anims = [FadeTransform(self.line2, new), FadeIn(chk, scale=0.5), FadeIn(self.tray_x("B", ok=True), scale=0.5),
                 self.tray[1].box.animate.set_stroke(C_MATCH, width=5), Create(glow)]
        if not quick:
            tag = self.own_tag_at(VGroup(lat("AIRPLANE", 24, color=C_VEH, weight=BOLD), lat("→", 26, color=INK),
                                         lat("HANGAR", 24, color=C_BLD, weight=BOLD), check_mark(r=0.12)
                                         ).arrange(RIGHT, buff=0.14), C_MATCH)
            anims.append(FadeIn(tag, shift=LEFT * 0.2))
        self.sfx("sparkle", -12)
        self.play(*anims, run_time=0.5 if not quick else 0.4)
        self.line2 = new
        self.play(Indicate(VGroup(self.line1, new), color=C_MATCH, scale_factor=1.04),
                  Flash(hg.sign, color=C_MATCH, line_length=0.25), run_time=max(1 / 30, c.left(0.7)))

    def beat_tt_test(self, c):
        """TikTok: four fast dispatches — plank, train, truck fail; the airplane fits."""
        self.beat_tryC(c, quick=True)
        c.until(self.at(c, "ትሬይን") - 0.1)
        self.play(self.tray[0].box.animate.set_stroke(C_ACC, width=4), run_time=0.15)
        self.beat_tryA(c, quick=True)
        c.until(self.at(c, "ትራክ") - 0.1)
        self.play(self.tray[3].box.animate.set_stroke(C_ACC, width=4), run_time=0.15)
        self.beat_tryD(c, quick=True)
        c.until(self.at(c, "ኤርፕሌን") - 0.1)
        self.play(self.tray[1].box.animate.set_stroke(C_ACC, width=4), run_time=0.15)
        self.beat_tryB(c, quick=True)

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        self.beat_why_wrong(c, {
            "A": [am("ቤቱ DEPOT ነው · rails only", 22, color=INK)],
            "C": [am("ተሽከርካሪ አይደለም · a ship's floor", 22, color=INK)],
            "D": [am("ቤቱ GARAGE ነው · like a car", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 36
        body = [am("① AUTOMOBILE የሚመስለውን አትምረጡ", f, weight=BOLD),
                am("② ከ HANGAR ጋር የሚገጥመውን ፈልጉ", f, weight=BOLD),
                lat("CAR → GARAGE  ·  AIRPLANE → HANGAR", f - 6, weight=BOLD,
                    t2c={"CAR": C_VEH, "AIRPLANE": C_VEH, "GARAGE": C_BLD, "HANGAR": C_BLD})]
        g = self.card("የፈተና ምክር · analogy", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, b in zip(("ከመኪና", "ከሃንጋር", "የሚገጥመውን"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["GARAGE = የመኪና ማቆሚያ", "HANGAR = የአውሮፕላን ማቆሚያ", "TRUCK = የ GARAGE ነው"]


# =============================================================== YouTube 16:9
class YouTube(Q04):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.remove(*self.hook)
            self.beat_brand(c)
        self.build_question(Q, highlight=("________",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(self.at(c, "ኦቶሞቢል"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "ባዶውን"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=max(0.3, c.left(0.6)))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("garage") as c:
            self.beat_garage(c)
        with self.cue("bridge") as c:
            self.beat_bridge(c)
        with self.cue("map") as c:
            self.beat_map(c)
        with self.cue("dispatch") as c:
            self.beat_dispatch(c)
        with self.cue("tryD") as c:
            self.beat_tryD(c)
        with self.cue("tryA") as c:
            self.beat_tryA(c)
        with self.cue("tryC") as c:
            self.beat_tryC(c)
        with self.cue("tryB") as c:
            self.beat_tryB(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[3][2].set_color(INK)
            self.opts[3][0].set_stroke(DIM, width=2.5)
            self.beat_answer(c, "B", VERDICT)
        with self.cue("whynot") as c:
            self.beat_whynot(c)
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_tip(c)
        with self.cue("recap") as c:
            self.clear(c.t(0.06))
            self.beat_recap(c, RECAP)
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 5, "PHONEY — ተመሳሳይ ቃል (synonym)")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q04):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, quick=True)
        self.build_question(Q, highlight=("________",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.remove(*self.hook)
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=max(0.3, c.left(0.7)))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bridge") as c:
            self.clear(0.3)
            self.build_lines()
            P = self.build_map()
            self.play(Write(self.line1), run_time=0.7)
            c.until(self.at(c, "ጋራዥ፣"))
            ca = P["ca"]
            home = ca.get_center()
            ca.shift(LEFT * (ca.get_right()[0] + config.frame_width / 2 + 0.2))
            self.add(ca)
            self.play(Create(P["ground"]), FadeIn(P["ga"], shift=UP * 0.2), FadeIn(P["lbl"]["garage"]), run_time=0.4)
            self.play(ca.animate.move_to(home), run_time=0.8)
            self.play(FadeIn(VGroup(P["hb"], P["de"], P["rl"]), shift=UP * 0.2), FadeIn(P["sh"]), FadeIn(P["tn"]),
                      FadeIn(P["lbl"]["harbour"]), FadeIn(P["lbl"]["depot"]), run_time=0.5)
            c.until(self.at(c, "ሃንጋርስ"))
            self.build_tray()
            self.sfx("whoosh", -10)
            self.play(FadeIn(P["hg"], shift=UP * 0.3), FadeIn(P["hq"], scale=0.4), Write(self.line2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.15), run_time=0.6)
            self.play(Wiggle(P["hq"], scale_value=1.3), run_time=max(1 / 30, c.left(0.5)))
        with self.cue("tt_test") as c:
            self.beat_tt_test(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 5", 60, weight=BOLD, color=C_ACCENT)
                         ).arrange(DOWN, buff=0.3).move_to(L["cx"] * RIGHT + UP * 2.4)
            icons = self.cta_icons().next_to(nxt, DOWN, buff=1.0)
            self.sfx("whoosh", -10)
            self.play(FadeIn(nxt, shift=LEFT * 0.5), run_time=c.t(0.25))
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.3), run_time=c.t(0.3))
            self.play(Indicate(icons[1], color=C_BAD), run_time=max(0.3, c.left(0.6)))
        self.wait(0.5)


# =============================================================== Thumbnail (build.sh): variant A
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
