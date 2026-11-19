"""EUEE 2017 E.C. Biology · Question 1 — which Ethiopian institute houses a major gene bank in Africa?

Answer B: Institute of Biodiversity Conservation (IBC; renamed Ethiopian Biodiversity Institute, EBI).

Animation:
    bank analogy (coins -> seeds) -> a seed is dried, then carried into a cold room (thermometer 25 °C -> -18 °C,
    the usual long-term seed-storage temperature, labelled "typical") -> shelves of labelled jars
    (teff, barley, sorghum, wheat) -> nameplate on the vault -> four institute cards, each with an icon for
    what it is actually known for (A teaching, B gene bank, C disease research / endod, D leprosy & TB).
Coffee is deliberately NOT shown in a jar: coffee seeds do not survive dry cold storage and are kept as
living trees in field gene banks.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
SCRIPT = json.loads((HERE / "script.json").read_text())
Q = SCRIPT["question"]

C_COLD = "#7DD3FC"      # gene bank / cold storage — icy blue, everywhere
C_SEED = "#E0B252"      # seeds — amber
C_UNI = C_ACCENT        # A: university teaching — violet
C_DIS = "#FB923C"       # C: disease research (pathobiology) — orange
C_TB = "#F472B6"        # D: leprosy & TB — pink
VAULT_FILL = "#0B2033"
CROPS = [("ጤፍ", "teff", "#EADBB8", 0.028, 30), ("ገብስ", "barley", "#D9B66A", 0.06, 11),
         ("ማሽላ", "sorghum", "#C2552F", 0.055, 12), ("ስንዴ", "wheat", "#E0A84A", 0.06, 11)]


# ------------------------------------------------------------------ small drawings
def seed(color=C_SEED, s=1.0):
    e = Ellipse(width=0.2, height=0.3, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=1.5)
    crease = Line(e.get_top() + DOWN * 0.05, e.get_bottom() + UP * 0.05, stroke_color="#7C5A1E", stroke_width=1.5)
    return VGroup(e, crease).scale(s).set_z_index(9)


def snowflake(r=0.35, color=C_COLD, w=4):
    g = VGroup()
    for k in range(6):
        d = rotate_vector(UP, k * PI / 3)
        g.add(Line(ORIGIN, d * r, color=color, stroke_width=w))
        b = d * r * 0.6
        g.add(Line(b, b + rotate_vector(d, PI / 4) * r * 0.3, color=color, stroke_width=w))
        g.add(Line(b, b + rotate_vector(d, -PI / 4) * r * 0.3, color=color, stroke_width=w))
    return g


def sun(r=0.38):
    disc = Circle(radius=r, fill_color=C_ACC, fill_opacity=1, stroke_width=0)
    rays = VGroup(*[Line(rotate_vector(RIGHT, a) * r * 1.25, rotate_vector(RIGHT, a) * r * 1.65, color=C_ACC, stroke_width=4)
                    for a in np.linspace(0, TAU, 10, endpoint=False)])
    return VGroup(rays, disc)


def droplet(s=0.18, color="#60A5FA"):
    d = VMobject(fill_color=color, fill_opacity=1, stroke_width=0)
    d.set_points_smoothly([UP * 1.0, RIGHT * 0.45 + DOWN * 0.3, DOWN * 0.75, LEFT * 0.45 + DOWN * 0.3, UP * 1.0])
    return d.scale(s)


def grain_plant(h=1.8):
    stem = Line(DOWN * h / 2, UP * h / 2, color="#65A30D", stroke_width=5)
    leaves = VGroup(*[ArcBetweenPoints(stem.point_from_proportion(p), stem.point_from_proportion(p) + RIGHT * sgn * 0.45 + UP * 0.25,
                                       angle=-sgn * 0.6, color="#65A30D", stroke_width=4) for p, sgn in ((0.25, 1), (0.45, -1))])
    ear = VGroup(*[seed(s=0.75).rotate(sgn * 0.5).move_to(stem.get_end() + DOWN * 0.13 * i + RIGHT * sgn * 0.09)
                   for i in range(5) for sgn in (-1, 1)])
    return VGroup(stem, leaves, ear)


def bank_building(w=3.0, sign="BANK", color=C_ACC):
    base = Rectangle(width=w, height=0.22, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0)
    pillars = VGroup(*[Rectangle(width=0.22, height=1.3, fill_color="#E2E8F0", fill_opacity=1, stroke_width=0)
                       for _ in range(4)]).arrange(RIGHT, buff=(w - 0.4 - 4 * 0.22) / 3).next_to(base, UP, buff=0)
    beam = Rectangle(width=w, height=0.18, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0).next_to(pillars, UP, buff=0)
    roof = Polygon(beam.get_corner(UL), beam.get_corner(UR), beam.get_top() + UP * 0.75, fill_color="#94A3B8",
                   fill_opacity=1, stroke_width=0)
    label = lat(sign, 26, color=color, weight=BOLD).move_to(roof.get_center() + DOWN * 0.1)
    return VGroup(base, pillars, beam, roof, label)


def coin():
    c = Circle(radius=0.2, fill_color=C_ACC, fill_opacity=1, stroke_color="#A16207", stroke_width=3)
    return VGroup(c, am("ብር", 14, color="#713F12", weight=BOLD).move_to(c))


def jar(name_am, name_en, color, r, n, s=1.0):
    glass = RoundedRectangle(corner_radius=0.14, width=1.0, height=1.15, stroke_color=C_COLD, stroke_width=3,
                             fill_color="#12324D", fill_opacity=0.9)
    lid = RoundedRectangle(corner_radius=0.05, width=1.08, height=0.18, fill_color="#94A3B8", fill_opacity=1,
                           stroke_width=0).next_to(glass, UP, buff=0)
    rng = np.random.default_rng(len(name_en))
    seeds = VGroup().set_z_index(3)
    rows = max(3, int(0.7 / (2.2 * r)))
    for i in range(n * rows // 3):
        x = rng.uniform(-0.38 + r, 0.38 - r)
        y = -0.5 + r + (i % rows) * (0.7 / rows) + rng.uniform(-0.02, 0.02)
        seeds.add(Ellipse(width=2 * r, height=2.6 * r, fill_color=color, fill_opacity=1, stroke_width=0)
                  .move_to(glass.get_center() + RIGHT * x + UP * y).set_z_index(3))
    tag = VGroup(am(name_am, 26, weight=BOLD), lat(name_en, 18, color=DIM)).arrange(DOWN, buff=0.06).next_to(glass, DOWN, buff=0.12)
    g = VGroup(glass, lid, seeds, tag).scale(s)
    g.glass, g.seeds, g.tag = glass, seeds, tag
    return g


def thermometer(T, h=1.7):
    tube = RoundedRectangle(corner_radius=0.11, width=0.22, height=h, stroke_color=INK, stroke_width=2.5, fill_color=BG, fill_opacity=1)
    bulb = Circle(radius=0.19, fill_color=C_COLD, fill_opacity=1, stroke_color=INK, stroke_width=2.5).move_to(tube.get_bottom())
    g = VGroup(tube, bulb)

    def merc():
        frac = np.clip((T.get_value() + 25) / 55, 0.03, 1)
        col = interpolate_color(ManimColor(C_COLD), ManimColor(C_BAD), np.clip((T.get_value() + 18) / 43, 0, 1))
        bot = bulb.get_center()
        return Rectangle(width=0.1, height=(h - 0.1) * frac, fill_color=col, fill_opacity=1, stroke_width=0).move_to(
            bot, aligned_edge=DOWN)
    m = always_redraw(merc)
    num = DecimalNumber(T.get_value(), num_decimal_places=0, include_sign=False, font_size=34, color=C_COLD)
    unit = lat("°C", 24, color=C_COLD)
    num.add_updater(lambda d: d.set_value(T.get_value()).next_to(tube, RIGHT, buff=0.18))
    unit.add_updater(lambda u: u.next_to(num, RIGHT, buff=0.06))
    num.update(); unit.update()
    return VGroup(g, m, num, unit)


def cap_icon(color=C_UNI):
    board = Polygon([-0.6, 0, 0], [0, 0.25, 0], [0.6, 0, 0], [0, -0.25, 0], fill_color="#312E81", fill_opacity=1,
                    stroke_color=color, stroke_width=3)
    base = Rectangle(width=0.62, height=0.28, fill_color="#312E81", fill_opacity=1, stroke_color=color,
                     stroke_width=3).next_to(board, DOWN, buff=-0.12)
    tassel = VGroup(Line(ORIGIN, RIGHT * 0.45 + DOWN * 0.05, color=C_ACC, stroke_width=3),
                    Line(RIGHT * 0.45 + DOWN * 0.05, RIGHT * 0.45 + DOWN * 0.4, color=C_ACC, stroke_width=3),
                    Dot(RIGHT * 0.45 + DOWN * 0.42, radius=0.05, color=C_ACC))
    book = VGroup(Polygon([-0.5, 0, 0], [0, -0.08, 0], [0, -0.38, 0], [-0.5, -0.3, 0], fill_color=color, fill_opacity=0.7, stroke_color=INK, stroke_width=2),
                  Polygon([0.5, 0, 0], [0, -0.08, 0], [0, -0.38, 0], [0.5, -0.3, 0], fill_color=color, fill_opacity=0.7, stroke_color=INK, stroke_width=2))
    book.next_to(base, DOWN, buff=0.12)
    return VGroup(base, board, tassel, book)


def vault_icon():
    j = RoundedRectangle(corner_radius=0.1, width=0.6, height=0.7, stroke_color=C_COLD, stroke_width=3, fill_color="#12324D", fill_opacity=1)
    lid = Rectangle(width=0.66, height=0.12, fill_color="#94A3B8", fill_opacity=1, stroke_width=0).next_to(j, UP, buff=0)
    ss = VGroup(*[seed(s=0.55).move_to(j.get_center() + RIGHT * dx + DOWN * dy) for dx, dy in
                  ((-0.14, 0.18), (0.0, 0.2), (0.14, 0.18), (-0.07, 0.02), (0.08, 0.02))])
    sf = snowflake(0.28).next_to(j, RIGHT, buff=0.12).shift(UP * 0.2)
    return VGroup(j, lid, ss, sf)


def snail_icon(color=C_DIS):
    shell = ParametricFunction(lambda t: np.array([(0.04 + 0.032 * t) * np.cos(t), (0.04 + 0.032 * t) * np.sin(t), 0]),
                               t_range=[0, 3.2 * PI], color=color, stroke_width=4)
    body = RoundedRectangle(corner_radius=0.1, width=1.0, height=0.2, fill_color=color, fill_opacity=0.6, stroke_width=0)
    body.next_to(shell, DOWN, buff=-0.05).shift(RIGHT * 0.15)
    horns = VGroup(Line(body.get_right() + LEFT * 0.08, body.get_right() + UP * 0.32 + RIGHT * 0.05, color=color, stroke_width=3),
                   Line(body.get_right() + LEFT * 0.16, body.get_right() + UP * 0.3 + LEFT * 0.12, color=color, stroke_width=3))
    sn = VGroup(shell, body, horns)
    stem = Line(DOWN * 0.45, UP * 0.4, color="#65A30D", stroke_width=4)
    berries = VGroup(*[Dot(stem.get_end() + np.array([dx, dy, 0]), radius=0.07, color="#C084FC")
                       for dx, dy in ((0, 0), (-0.12, -0.12), (0.12, -0.12), (0, -0.24), (-0.12, -0.36), (0.12, -0.36))])
    plant = VGroup(stem, berries, lat("endod", 16, color=DIM).next_to(stem, DOWN, buff=0.06))
    return VGroup(sn, plant).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)


def bacteria_icon(color=C_TB):
    def rod(angle):
        r = RoundedRectangle(corner_radius=0.12, width=0.95, height=0.26, fill_color=color, fill_opacity=0.55,
                             stroke_color=color, stroke_width=3)
        dots = VGroup(*[Dot(RIGHT * x, radius=0.035, color=WHITE) for x in (-0.25, 0, 0.25)])
        return VGroup(r, dots).rotate(angle)
    return VGroup(rod(0.5).shift(LEFT * 0.15), rod(-0.35).shift(RIGHT * 0.35 + DOWN * 0.3), rod(1.2).shift(RIGHT * 0.5 + UP * 0.3))


def institute_icon(color=DIM):
    base = Rectangle(width=0.9, height=0.12, fill_color=color, fill_opacity=1, stroke_width=0)
    cols = VGroup(*[Rectangle(width=0.1, height=0.45, fill_color=color, fill_opacity=1, stroke_width=0) for _ in range(4)]
                  ).arrange(RIGHT, buff=0.12).next_to(base, UP, buff=0)
    roof = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).stretch_to_fit_width(1.0).stretch_to_fit_height(0.3).next_to(cols, UP, buff=0)
    return VGroup(base, cols, roof)


INSTITUTES = {   # letter: (short English name, Amharic role, English role, colour, icon maker)
    "A": ("AAU Biology Department", "ማስተማርና ምርምር", "university teaching", C_UNI, cap_icon),
    "B": ("Institute of Biodiversity Conservation", "gene bank · የዘር ክምችት", "now: EBI", C_COLD, vault_icon),
    "C": ("Aklilu Lemma Inst. of Pathobiology", "የበሽታ ምርምር", "bilharzia · endod", C_DIS, snail_icon),
    "D": ("Armauer Hansen Research Inst.", "leprosy · TB ምርምር", "ሥጋ ደዌ · ቲቢ", C_TB, bacteria_icon),
}


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Biology · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ timing helper
    def at(self, c, needle, occurrence=0):
        """time (s into cue c) when the narrator reaches `needle` in the tts text:
        char-proportional estimate, snapped to the nearest detected phrase onset (≤ 1.2 s away)."""
        tts = SCRIPT["cues"][c.id]["tts"]
        i = -1
        for _ in range(occurrence + 1):
            i = tts.find(needle, i + 1)
        est = max(0, i) / len(tts) * c.dur
        if c.onsets:
            best = min(c.onsets, key=lambda o: abs(o - est))
            if abs(best - est) <= 1.2:
                return best
        return est

    # ------------------------------------------------------------------ hook
    def beat_hook1(self, c):
        cx = L["cx"]
        title = am("ዘሮቹ የት ይጠበቃሉ?", L["title"] - 6, weight=BOLD).to_edge(UP, buff=1.4 if PORTRAIT else 0.7).set_x(cx)
        door = RoundedRectangle(corner_radius=0.2, width=2.6, height=2.9, fill_color=VAULT_FILL, fill_opacity=1,
                                stroke_color=C_COLD, stroke_width=5).move_to(RIGHT * cx + DOWN * (0.7 if PORTRAIT else 0.75))
        wheel = VGroup(Circle(radius=0.55, color=C_COLD, stroke_width=5),
                       *[Line(ORIGIN, rotate_vector(RIGHT * 0.55, a), color=C_COLD, stroke_width=4) for a in (0, PI / 2, PI, 3 * PI / 2)]
                       ).move_to(door)
        q = lat("?", 90, color=C_ACC, weight=BOLD)
        crops = VGroup(*[jar(a, e, col, r, n, s=0.9) for a, e, col, r, n in CROPS[:3]])
        crops.arrange(RIGHT, buff=0.35 if PORTRAIT else 0.6).next_to(title, DOWN, buff=0.35).set_x(cx)
        if PORTRAIT:
            crops.scale(0.8).next_to(title, DOWN, buff=0.4).set_x(cx)
            door.next_to(crops, DOWN, buff=0.9).set_x(cx)
            wheel.move_to(door)
        else:
            door.shift(RIGHT * 2.4)
            wheel.move_to(door)
            crops.next_to(door, LEFT, buff=1.4)
        q.move_to(door.get_top() + UP * 0.55)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(door), Create(wheel), run_time=c.t(0.2))
        self.play(LaggedStart(*[FadeIn(j, shift=DOWN * 0.3) for j in crops], lag_ratio=0.3), run_time=c.t(0.3))
        self.play(Rotate(wheel, PI / 2), FadeIn(q, scale=0.5), run_time=c.t(0.2))
        self.play(Wiggle(q), run_time=c.left(0.7))
        self.hook = VGroup(title, door, wheel, q, crops)

    def build_backs(self):
        cards = VGroup()
        for letter in "ABCD":
            box = RoundedRectangle(corner_radius=0.18, width=2.2 if not PORTRAIT else 2.6, height=2.3, fill_color=C_CARD,
                                   fill_opacity=1, stroke_color=DIM, stroke_width=3)
            ic = institute_icon(INK).scale(1.1).move_to(box.get_center() + UP * 0.25)
            lt = lat(letter, 44, color=C_ACCENT, weight=BOLD).next_to(ic, DOWN, buff=0.25)
            cards.add(VGroup(box, ic, lt))
        if PORTRAIT:
            cards.arrange_in_grid(2, 2, buff=0.35)
        else:
            cards.arrange(RIGHT, buff=0.45)
        return cards

    def beat_hook2(self, c, f=1.0):
        backs = self.build_backs()
        title = VGroup(lat("gene bank", L["title"] - 4, color=C_COLD, weight=BOLD), lat("?", L["title"], color=C_ACC, weight=BOLD)
                       ).arrange(RIGHT, buff=0.2)
        title.to_edge(UP, buff=1.4 if PORTRAIT else 0.9).set_x(L["cx"])
        backs.next_to(title, DOWN, buff=0.6).set_x(L["cx"])
        if hasattr(self, "hook"):
            self.play(FadeOut(self.hook, shift=UP * 0.3), run_time=c.t(0.08))
        self.sfx("pop", -8)
        self.play(FadeIn(title, shift=DOWN * 0.2),
                  LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in backs], lag_ratio=0.2), run_time=c.t(0.35 * f))
        self.play(LaggedStart(*[Wiggle(b) for b in backs], lag_ratio=0.15), run_time=c.left(0.75))
        self.hook = VGroup(title, backs)

    # ------------------------------------------------------------------ question
    def beat_q(self, c):
        self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
        c.until(self.at(c, "ከሚከተሉት"))
        self.play(Write(self.q_stem), run_time=c.run_until(max(self.at(c, "ጂን"), c.elapsed + c.t(0.3))))
        if len(self.q_hl):
            box = SurroundingRectangle(self.q_hl, color=C_COLD, buff=0.07, corner_radius=0.08)
            self.play(self.q_hl.animate.set_color(C_COLD), Create(box), run_time=c.left(0.4))
            self.q_box = box
        self.wait(max(0, c.left(0.2)))

    def beat_opts(self, c, letters_tts=("ኤ፣", "ቢ፣", "ሲ፣", "ዲ፣")):
        for i, (row, needle) in enumerate(zip(self.opts, letters_tts)):
            c.until(self.at(c, needle) - 0.05)
            self.sfx("pop", -14)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=min(0.35, c.t(0.06)))
            self.play(Indicate(row[1], color=C_ACC, scale_factor=1.3), run_time=min(0.5, c.t(0.06)))
        self.wait(max(0, c.left(0.2)))

    def beat_trap(self, c):
        A = self.opts[0]
        w = self.phrase(A, "University")
        u = Underline(w, color=C_ACC, stroke_width=5, buff=0.04)
        qm = lat("?", 34, color=C_ACC, weight=BOLD).move_to(A[0].get_right() + LEFT * 0.45)
        self.play(A[0].animate.set_stroke(C_ACC, width=5), w.animate.set_color(C_ACC), Create(u), run_time=c.t(0.18))
        self.play(FadeIn(qm, scale=0.4), Wiggle(w), run_time=c.t(0.25))
        c.until(self.at(c, "ግን") - 0.1)
        gb = self.q_hl if len(self.q_hl) else self.q_stem
        self.play(Indicate(gb, color=C_COLD, scale_factor=1.2), run_time=c.left(0.7))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("let's open the gene bank", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the gene bank
    def beat_bank(self, c):
        cx = L["cx"]
        b = bank_building(3.2 if not PORTRAIT else 3.0).move_to(RIGHT * cx + DOWN * 0.1)
        coins = VGroup(*[coin().move_to(b.get_top() + UP * 1.4 + RIGHT * (i - 1) * 0.6) for i in range(3)])
        self.play(FadeIn(b, shift=UP * 0.2), run_time=c.t(0.15))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(k, shift=DOWN * 0.3) for k in coins], lag_ratio=0.25), run_time=c.t(0.12))
        self.play(LaggedStart(*[k.animate.move_to(b[1].get_center() + RIGHT * (i - 1) * 0.5) .set_opacity(0)
                                for i, k in enumerate(coins)], lag_ratio=0.2), run_time=c.t(0.15))
        self.remove(coins)
        c.until(self.at(c, "ገንዘብ ሳይሆን") - 0.1)
        seeds = VGroup(*[seed(col).move_to(b.get_top() + UP * 1.4 + RIGHT * (i - 1) * 0.6)
                         for i, col in enumerate((CROPS[0][2], CROPS[1][2], CROPS[2][2]))])
        new_sign = lat("GENE BANK", 26, color=C_COLD, weight=BOLD).move_to(b[4])
        cross = VGroup(*[Cross(k, stroke_color=C_BAD, stroke_width=4, scale_factor=0.7) for k in coins])
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.3) for s in seeds], lag_ratio=0.2),
                  Transform(b[4], new_sign), b[3].animate.set_fill(C_COLD, opacity=0.35), run_time=c.t(0.18))
        self.sfx("ding", -12)
        self.play(LaggedStart(*[s.animate.move_to(b[1].get_center() + RIGHT * (i - 1) * 0.5) for i, s in enumerate(seeds)],
                              lag_ratio=0.2), run_time=c.left(0.5))
        self.play(Indicate(b[4], color=C_COLD), run_time=c.left(0.7))
        del cross
        self.bank = VGroup(b, seeds)

    def cold_layout(self):
        if PORTRAIT:
            return dict(plant=np.array([-2.3, 3.4, 0]), sun=np.array([1.2, 3.6, 0]), room=np.array([-0.3, 0.0, 0]), room_wh=(5.2, 3.0))
        return dict(plant=np.array([-5.4, 0.2, 0]), sun=np.array([-2.0, 1.2, 0]), room=np.array([3.0, 0.0, 0]), room_wh=(5.6, 3.8))

    def build_room(self, P, label=True):
        w, h = P["room_wh"]
        room = RoundedRectangle(corner_radius=0.25, width=w, height=h, fill_color=VAULT_FILL, fill_opacity=1,
                                stroke_color=C_COLD, stroke_width=5).move_to(P["room"])
        sf = snowflake(0.32).move_to(room.get_corner(UL) + RIGHT * 0.55 + DOWN * 0.55)
        name = lat("GENE BANK", 30, color=C_COLD, weight=BOLD).next_to(sf, RIGHT, buff=0.3)
        self.T = ValueTracker(25)
        th = thermometer(self.T, h=1.5 if PORTRAIT else 1.8)
        th[0].move_to(room.get_right() + LEFT * 1.35 + DOWN * 0.15)
        th[1].update(); th[2].update(); th[3].update()
        shelf = Line(room.get_left() + RIGHT * 0.4 + DOWN * h * 0.3, th[0].get_left() + LEFT * 0.35 + DOWN * h * 0.3,
                     color=C_COLD, stroke_width=3, stroke_opacity=0.6)
        return VGroup(room, sf, name, shelf), th

    def beat_cold(self, c, quick=False):
        P = self.cold_layout()
        room, th = self.build_room(P)
        plant = grain_plant(1.6 if not PORTRAIT else 1.4).move_to(P["plant"])
        sn = sun(0.34 if PORTRAIT else 0.38).move_to(P["sun"])
        lbl1 = VGroup(lat("1", 26, color=C_ACC, weight=BOLD), am("ማድረቅ", 26), lat("dry", 20, color=DIM)).arrange(RIGHT, buff=0.12)
        lbl1.next_to(sn, DOWN, buff=0.5 if not PORTRAIT else 0.35)
        lbl2 = VGroup(lat("2", 26, color=C_COLD, weight=BOLD), am("ቀዝቃዛ ክፍል", 26), lat("cold", 20, color=DIM)).arrange(RIGHT, buff=0.12)
        lbl2.next_to(room[0], UP, buff=0.2)
        if PORTRAIT:
            lbl2.next_to(room[0], UP, buff=0.15).align_to(room[0], RIGHT)
        s = seed(s=1.6).move_to(plant[2][0].get_center())
        drops = VGroup(*[droplet(0.13).move_to(s.get_center() + RIGHT * dx) for dx in (-0.25, 0.0, 0.25)])
        self.play(FadeIn(plant), FadeIn(sn), FadeIn(room), FadeIn(th[0]), FadeIn(th[1]), FadeIn(th[2]), FadeIn(th[3]),
                  run_time=c.t(0.12))
        self.add(s)
        # 1. dry: the seed moves under the sun, droplets rise and vanish
        self.play(s.animate.move_to(P["sun"] + DOWN * (0.95 if not PORTRAIT else 0.85)), FadeIn(lbl1), run_time=c.t(0.12))
        drops.move_to(s.get_center() + UP * 0.05)
        self.add(drops)
        self.play(LaggedStart(*[d.animate.shift(UP * 0.9).set_opacity(0).scale(0.5) for d in drops], lag_ratio=0.25),
                  Rotate(sn[0], PI / 5), run_time=c.t(0.14))
        self.remove(drops)
        # 2. cold: into the room, temperature falls
        if not quick:
            c.until(self.at(c, "ከዚያም") - 0.1)
        target = room[3].get_center() + LEFT * (0.6 if not PORTRAIT else 0.4) + UP * 0.3
        self.play(FadeIn(lbl2), MoveAlongPath(s, ArcBetweenPoints(s.get_center(), target, angle=-0.8)), run_time=c.t(0.14))
        self.sfx("whoosh", -14)
        self.play(self.T.animate.set_value(-18), Rotate(room[1], PI / 3), run_time=c.t(0.22), rate_func=smooth)
        note = lat("typical long-term storage", 18, color=DIM).next_to(th[0], DOWN, buff=0.3).shift(RIGHT * 0.2)
        if PORTRAIT:
            note.next_to(room[0], DOWN, buff=0.15).align_to(room[0], RIGHT)
        self.play(FadeIn(note), run_time=c.t(0.05))
        if not quick:
            c.until(self.at(c, "እንዲህ") - 0.1)
            ok = VGroup(check_mark(r=0.2), am("ለብዙ ዓመታት በሕይወት", 24, color=C_GOOD)).arrange(RIGHT, buff=0.15)
            ok.next_to(s, UP, buff=0.35)
            if not PORTRAIT:
                ok.next_to(s, UP, buff=0.3).shift(RIGHT * 0.6)
            self.sfx("ding", -12)
            self.play(FadeIn(ok, scale=0.6), Flash(s, color=C_GOOD, line_length=0.2), run_time=c.left(0.5))
        self.cold = dict(room=room, th=th, seed=s, plant=plant, sun=sn, lbl=VGroup(lbl1, lbl2), note=note)

    def jar_row(self, n=4, scale=None):
        js = VGroup(*[jar(a, e, col, r, k) for a, e, col, r, k in CROPS[:n]])
        if PORTRAIT:
            js.arrange_in_grid(2, 2, buff=(0.7, 0.35)).scale(scale or 0.95)
        else:
            js.arrange(RIGHT, buff=0.55).scale(scale or 1.0)
        return js

    def beat_jars(self, c):
        d = self.cold
        th = d["th"]
        self.play(FadeOut(d["plant"]), FadeOut(d["sun"]), FadeOut(d["lbl"]), FadeOut(d["seed"]), FadeOut(d["note"]),
                  *[FadeOut(m) for m in self.mobjects if m not in (d["room"], th, *th, self._sub) and m not in d.values()],
                  run_time=c.t(0.06))
        # zoom into the cold room: it becomes the whole vault
        cx = L["cx"]
        if PORTRAIT:
            W, H, ctr = 6.4, 6.2, np.array([cx, 1.85, 0])
        else:
            W, H, ctr = 12.4, 5.0, np.array([0, 0.95, 0])
        big = RoundedRectangle(corner_radius=0.3, width=W, height=H, fill_color=VAULT_FILL, fill_opacity=1,
                               stroke_color=C_COLD, stroke_width=5).move_to(ctr)
        sf = snowflake(0.32).move_to(big.get_corner(UL) + RIGHT * 0.6 + DOWN * 0.55)
        name = lat("GENE BANK", 30, color=C_COLD, weight=BOLD).next_to(sf, RIGHT, buff=0.3)
        th_target = big.get_corner(UR) + LEFT * (1.0 if PORTRAIT else 1.4) + DOWN * (0.6 + th[0][0].height / 2)
        self.play(ReplacementTransform(d["room"][0], big), ReplacementTransform(d["room"][1], sf),
                  ReplacementTransform(d["room"][2], name), FadeOut(d["room"][3]),
                  th[0].animate.move_to(th_target + DOWN * 0.0 + LEFT * 0.0), run_time=c.t(0.12))
        js = self.jar_row()
        if PORTRAIT:
            js.move_to(big.get_center() + DOWN * 0.45 + LEFT * 0.35)
        else:
            js.move_to(big.get_center() + DOWN * 0.25 + LEFT * 0.6)
        shelves = VGroup(*[Line(LEFT * 0.1, RIGHT * 0.1, color=C_COLD, stroke_width=3, stroke_opacity=0.6)
                           .put_start_and_end_on(np.array([big.get_left()[0] + 0.3, y, 0]), np.array([th[0].get_left()[0] - 0.3, y, 0]))
                           for y in sorted({round(j.glass.get_bottom()[1] - 0.02, 3) for j in js})])
        self.play(Create(shelves), run_time=c.t(0.05))
        for j, (am_name, *_rest) in zip(js, CROPS):
            c.until(self.at(c, am_name) - 0.1)
            self.sfx("pop", -16)
            self.play(FadeIn(VGroup(j.glass, j[1], j.tag), shift=DOWN * 0.15), run_time=min(0.4, c.t(0.04)))
            self.play(LaggedStart(*[FadeIn(sd, shift=DOWN * 0.25) for sd in j.seeds], lag_ratio=0.03), run_time=min(0.6, c.t(0.06)))
        c.until(self.at(c, "ኢትዮጵያ") - 0.1)
        brace = Brace(js if not PORTRAIT else js[:2], UP, color=C_SEED, buff=0.12)
        blbl = lat("crop diversity", 26, color=C_SEED, weight=BOLD).next_to(brace, UP, buff=0.08)
        more = lat("…", 60, color=C_COLD).next_to(js, RIGHT, buff=0.25) if not PORTRAIT else lat("…", 60, color=C_COLD).next_to(js, DOWN, buff=0.0)
        self.play(GrowFromCenter(brace), FadeIn(blbl), FadeIn(more), run_time=c.t(0.1))
        c.until(self.at(c, "እያንዳንዱ") - 0.1)
        self.play(LaggedStart(*[Indicate(j, color=C_SEED, scale_factor=1.08) for j in js], lag_ratio=0.2), run_time=c.left(0.7))
        self.vault = VGroup(big, sf, name, shelves, js, brace, blbl, more)
        self.vault_th = th

    def beat_ibc(self, c):
        big = self.vault[0]
        plate_t = lat("Institute of Biodiversity Conservation", 30 if not PORTRAIT else 26, color=BG, weight=BOLD)
        plate_t = fit(plate_t, L["max_w"] - 1.3)
        plate = VGroup(RoundedRectangle(corner_radius=0.14, width=plate_t.width + 0.5, height=plate_t.height + 0.35,
                                        fill_color=C_COLD, fill_opacity=1, stroke_width=0), plate_t)
        letter = self.badge("B", color=C_ACC, size=28)
        sign = VGroup(letter, plate).arrange(RIGHT, buff=0.2)
        fit(sign, L["max_w"] - 0.2)
        sign.next_to(big, DOWN, buff=0.22).set_x(L["cx"])
        self.play(FadeOut(self.vault[5]), FadeOut(self.vault[6]), run_time=c.t(0.05))
        self.sfx("sparkle", -10)
        self.play(FadeIn(plate, shift=UP * 0.25), run_time=c.t(0.15))
        self.play(FadeIn(letter, scale=0.5), Indicate(plate, color=WHITE, scale_factor=1.05), run_time=c.t(0.1))
        c.until(self.at(c, "ዛሬ") - 0.1)
        now = VGroup(lat("today →", 24, color=DIM), lat("Ethiopian Biodiversity Institute (EBI)", 26, color=C_COLD, weight=BOLD)
                     ).arrange(RIGHT, buff=0.2)
        fit(now, L["max_w"] - 0.4)
        # sit it inside the vault, across its top strip
        now.move_to(big.get_top() + DOWN * (1.25 if not PORTRAIT else 1.2)).set_x(L["cx"])
        bg = BackgroundRectangle(now, color=VAULT_FILL, fill_opacity=0.95, buff=0.1)
        self.play(FadeIn(bg), FadeIn(now, shift=LEFT * 0.3), run_time=c.t(0.15))
        self.play(Circumscribe(now, color=C_COLD), run_time=c.left(0.6))

    # ------------------------------------------------------------------ the four institutes
    def inst_card(self, letter):
        name, role_am, role_en, col, icon_fn = INSTITUTES[letter]
        if PORTRAIT:
            W, H = 3.1, 3.4
        else:
            W, H = 6.1, 2.95
        box = RoundedRectangle(corner_radius=0.2, width=W, height=H, fill_color=C_CARD, fill_opacity=1,
                               stroke_color=col, stroke_width=4)
        lt = self.badge(letter, color=col, size=24)
        icon = icon_fn()
        icon.scale_to_fit_height(0.95 if PORTRAIT else 1.35)
        if icon.width > (W - 0.5 if PORTRAIT else 1.9):
            icon.scale_to_fit_width(W - 0.5 if PORTRAIT else 1.9)
        nm = wrap(name, (W - 0.4) if PORTRAIT else (W - 2.6), 22 if PORTRAIT else 28, weight=BOLD)
        r1 = am(role_am, 24 if PORTRAIT else 32, color=col, weight=BOLD)
        r2 = am(role_en, 18 if PORTRAIT else 22, color=DIM)
        if PORTRAIT:
            text = VGroup(nm, r1, r2).arrange(DOWN, buff=0.12)
            fit(text, W - 0.35)
            lt.move_to(box.get_corner(UL) + RIGHT * 0.35 + DOWN * 0.32)
            icon.move_to(box.get_top() + DOWN * 0.95).shift(RIGHT * 0.2)
            text.next_to(icon, DOWN, buff=0.2).set_x(box.get_x())
        else:
            text = VGroup(nm, r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
            fit(text, W - 2.5)
            lt.move_to(box.get_corner(UL) + RIGHT * 0.38 + DOWN * 0.35)
            icon.move_to(box.get_left() + RIGHT * 1.2 + DOWN * 0.2)
            text.move_to(box.get_center() + RIGHT * 0.95)
            text.align_to(box.get_left() + RIGHT * 2.3, LEFT)
        return VGroup(box, lt, icon, text)

    def build_grid(self):
        cards = VGroup(*[self.inst_card(k) for k in "ABCD"])
        cards.arrange_in_grid(2, 2, buff=(0.25, 0.25) if not PORTRAIT else (0.2, 0.2))
        top = L["top"] if PORTRAIT else 3.55
        bottom = L["sub_top"] + 0.15
        if cards.height > top - bottom:
            cards.scale_to_fit_height(top - bottom)
        cards.move_to(RIGHT * L["cx"] + UP * (top + bottom) / 2)
        self.cards = cards
        return cards

    def show_card(self, c, i, first=False):
        card = self.cards[i]
        if first:
            B = self.cards[1]
            tick = check_mark(r=0.22).move_to(B[0].get_corner(UR) + LEFT * 0.38 + DOWN * 0.35)
            self.play(FadeIn(B, scale=0.92), FadeIn(tick, scale=0.5), run_time=c.t(0.12))
            self.cards_tick = tick
        self.sfx("pop", -12)
        self.play(FadeIn(card[0], scale=0.92), FadeIn(card[1]), run_time=c.t(0.1))
        self.play(GrowFromCenter(card[2]), run_time=c.t(0.12))
        nm, r1, r2 = card[3]
        self.play(FadeIn(nm), run_time=c.t(0.08))
        c.until(self.at(c, {"A": "በዋናነት", "C": "በበሽታዎች", "D": "በሥጋ"}["ABCD"[i]]) - 0.1)
        self.play(FadeIn(r1, shift=UP * 0.15), FadeIn(r2, shift=UP * 0.15), run_time=c.t(0.12))
        self.play(Indicate(card[2], color=card[0].get_stroke_color(), scale_factor=1.15), run_time=c.left(0.6))


VERDICT = {"A": False, "B": True, "C": False, "D": False}


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook1(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("gene bank",))
        with self.cue("q") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.beat_q(c)
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("bank") as c:
            self.beat_bank(c)
        with self.cue("cold") as c:
            self.clear(c.t(0.05))
            self.beat_cold(c)
        with self.cue("jars") as c:
            self.beat_jars(c)
        with self.cue("ibc") as c:
            self.beat_ibc(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            if hasattr(self, "q_box"):
                self.remove(self.q_box)
            self.beat_answer(c, "B", VERDICT)
        self.build_grid()
        for cid, i in (("cardA", 0), ("cardC", 2), ("cardD", 3)):
            with self.cue(cid) as c:
                if cid == "cardA":
                    self.clear(c.t(0.06))
                self.show_card(c, i, first=(cid == "cardA"))
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", [
                VGroup(lat("gene bank", 40, color=C_COLD, weight=BOLD), lat("→", 40), am("ዘር", 40, color=C_SEED, weight=BOLD)
                       ).arrange(RIGHT, buff=0.3),
                VGroup(lat("pathobiology", 40, color=C_DIS, weight=BOLD), lat("→", 40), am("በሽታ", 40, color=C_DIS, weight=BOLD)
                       ).arrange(RIGHT, buff=0.3)])
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "ማይክሮስኮፕ፦ ሁለቱ ነጥቦች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook2(c, f=0.7)
        self.build_question(Q, highlight=("gene bank",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            if len(self.q_hl):
                self.q_hl.set_color(C_COLD)
                self.play(Indicate(self.q_hl, color=C_COLD, scale_factor=1.3), run_time=c.left(0.7))
        with self.cue("tt_opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_vault") as c:
            self.clear(c.t(0.05))
            self.beat_cold(c, quick=True)
            room = self.cold["room"]
            js = VGroup(*[jar(a, e, col, r, k) for a, e, col, r, k in CROPS[:3]]).arrange(RIGHT, buff=0.2)
            js.scale_to_fit_width(room[0].width - 2.4)
            js.next_to(room[3], UP, buff=0.02).align_to(room[0].get_left() + RIGHT * 0.35, LEFT)
            for j in js:
                self.add(j)
            self.play(LaggedStart(*[FadeIn(j, shift=DOWN * 0.2) for j in js], lag_ratio=0.2), FadeOut(self.cold["seed"]),
                      run_time=c.left(0.7))
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "B", VERDICT)
        with self.cue("tt_cta") as c:
            self.clear(c.t(0.1))
            nxt = VGroup(am("ቀጣይ", 36, color=DIM), lat("Question 2", 60, weight=BOLD, color=C_ACCENT)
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
