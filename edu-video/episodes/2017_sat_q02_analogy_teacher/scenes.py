"""2017 E.C. SAT · Question 2 — analogy PHYSICIAN : HOSPITAL ; ____ : School  (answer B, Teacher).

Method (builds on Q1's bridge sentence): "being found in the place" is not enough; the bridge must name the ROLE.
Inside the hospital there are two kinds of people: the physician WORKS there (serves people), the patient IS SERVED.
Two buildings side by side, each with two role slots; people walk into the slot that matches their role. A balance
compares the role on the left pair (WORKS) with the role the candidate brings to the school.
Colour code: the worker role (physician, the blank, teacher) = orange, the served role (patient, student) = pink,
the places (hospital, school) = blue, the managers (supervisor, administrator) = teal, a match = green, a failed test = red.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]
C_WORK = "#FB923C"      # works there / the blank / teacher — orange
C_SERVED = "#F472B6"    # is served there: patient, student — pink
C_PLACE = C_VX          # hospital, school — blue
C_MGR = "#2DD4BF"       # manages: supervisor, administrator — teal
C_MATCH = C_VEL         # roles match — green
SKIN = "#B7794A"
WORDS = {"A": "Supervisor", "B": "Teacher", "C": "Administrator", "D": "Student"}
KIND = {"A": "supervisor", "B": "teacher", "C": "admin", "D": "student"}

if PORTRAIT:
    M = dict(hx=-1.95, sx=1.35, bs=0.8, sw=0.95, sh=1.0, soff=0.52, ps=0.8, pivx=-0.3, piv_dy=-0.9, beam=1.6,
             hang=0.7, tray_y=-2.2, tw=1.5, banner=4.9, banner2=4.42, font=22, rfont=16)
else:
    M = dict(hx=-4.15, sx=4.15, bs=1.15, sw=1.42, sh=1.25, soff=0.8, ps=1.05, pivx=0.0, piv_dy=0.5, beam=1.6,
             hang=0.8, tray_y=-2.4, tw=2.3, banner=3.6, banner2=3.05, font=30, rfont=21)


# ------------------------------------------------------------------ drawings
def person(kind, s=1.0):
    """simple figure ~1.0 tall; kind: physician, patient, teacher, student, supervisor, admin, mystery."""
    coat = {"physician": "#F1F5F9", "patient": "#93C5FD", "teacher": "#B45309", "student": "#7C3AED",
            "supervisor": "#64748B", "admin": "#1F2937", "mystery": BG}[kind]
    head = Circle(radius=0.16, fill_color=SKIN, fill_opacity=1, stroke_width=0).move_to(UP * 0.34)
    body = RoundedRectangle(corner_radius=0.17, width=0.5, height=0.5, fill_color=coat, fill_opacity=1,
                            stroke_width=0).move_to(DOWN * 0.1)
    legs = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.13, height=0.2, fill_color="#334155", fill_opacity=1,
                                     stroke_width=0).move_to(DOWN * 0.42 + RIGHT * dx) for dx in (-0.11, 0.11)])
    g = VGroup(legs, body, head)
    if kind == "mystery":
        for m in (head, body, legs):
            m.set_fill(opacity=0)
        out = VGroup(DashedVMobject(Circle(radius=0.16).move_to(head), num_dashes=10),
                     DashedVMobject(RoundedRectangle(corner_radius=0.17, width=0.5, height=0.5).move_to(body), num_dashes=16)
                     ).set_stroke(C_WORK, 3)
        g = VGroup(out, lat("?", 26, color=C_WORK, weight=BOLD).move_to(body))
    elif kind == "physician":
        cross = VGroup(Rectangle(width=0.12, height=0.04), Rectangle(width=0.04, height=0.12)).set_fill(C_BAD, 1)
        cross.set_stroke(width=0).move_to(body.get_center() + LEFT * 0.12 + UP * 0.08)
        steth = Arc(radius=0.13, start_angle=PI * 1.1, angle=PI * 0.8, stroke_color="#475569", stroke_width=4)
        steth.move_to(body.get_top() + DOWN * 0.12)
        g.add(cross, steth, Dot(steth.get_end() + DOWN * 0.08, radius=0.035, color="#475569"))
    elif kind == "patient":
        band = Rectangle(width=0.34, height=0.07, fill_color=WHITE, fill_opacity=1, stroke_width=0)
        band.rotate(-0.25).move_to(head.get_center() + UP * 0.06)
        plaster = VGroup(Rectangle(width=0.14, height=0.05), Rectangle(width=0.05, height=0.14)).set_fill("#FDE68A", 1)
        plaster.set_stroke(width=0).rotate(PI / 4).move_to(body.get_center() + RIGHT * 0.1 + DOWN * 0.05)
        g.add(band, plaster)
    elif kind == "teacher":
        book = Rectangle(width=0.18, height=0.22, fill_color="#FDE68A", fill_opacity=1, stroke_color="#78350F",
                         stroke_width=2).move_to(body.get_center() + LEFT * 0.3 + DOWN * 0.04)
        pointer = Line(body.get_right() + LEFT * 0.04, body.get_right() + RIGHT * 0.22 + UP * 0.42,
                       stroke_color="#E5E7EB", stroke_width=4)
        g.add(book, pointer)
    elif kind == "student":
        pack = RoundedRectangle(corner_radius=0.06, width=0.18, height=0.3, fill_color="#F59E0B", fill_opacity=1,
                                stroke_width=0).move_to(body.get_center() + RIGHT * 0.3)
        cap = Polygon([-0.2, 0, 0], [0.2, 0, 0], [0, 0.07, 0], fill_color="#0F172A", fill_opacity=1, stroke_width=0)
        cap.move_to(head.get_top() + DOWN * 0.02)
        g.add(pack, cap)
    elif kind == "supervisor":
        board = Rectangle(width=0.2, height=0.26, fill_color="#F8FAFC", fill_opacity=1, stroke_color="#92400E",
                          stroke_width=3).move_to(body.get_center() + LEFT * 0.3)
        lines = VGroup(*[Line(LEFT * 0.06, RIGHT * 0.06, stroke_color="#64748B", stroke_width=2) for _ in range(3)]
                       ).arrange(DOWN, buff=0.04).move_to(board)
        g.add(board, lines)
    elif kind == "admin":
        tie = Polygon([-0.04, 0, 0], [0.04, 0, 0], [0.05, -0.22, 0], [0, -0.28, 0], [-0.05, -0.22, 0],
                      fill_color=C_BAD, fill_opacity=1, stroke_width=0).move_to(body.get_center() + UP * 0.06)
        case = RoundedRectangle(corner_radius=0.03, width=0.26, height=0.18, fill_color="#92400E", fill_opacity=1,
                                stroke_width=0).move_to(body.get_center() + RIGHT * 0.36 + DOWN * 0.22)
        g.add(tie, case)
    g.scale(s)
    return g


def windows(rect, rows, cols, color="#7DD3FC"):
    w, h = rect.width, rect.height
    ws = VGroup(*[Square(side_length=min(w / (cols * 2.2), h / (rows * 2.6)), fill_color=color, fill_opacity=0.55,
                         stroke_width=0) for _ in range(rows * cols)])
    ws.arrange_in_grid(rows, cols, buff=(w / (cols * 2.6), h / (rows * 4.5)))
    return ws.move_to(rect.get_center() + UP * h * 0.12)


def hospital(s=1.0):
    body = Rectangle(width=2.6, height=1.6, fill_color="#1E293B", fill_opacity=1, stroke_color=C_PLACE, stroke_width=4)
    win = windows(body, 2, 4)
    door = Rectangle(width=0.5, height=0.55, fill_color="#0B1220", fill_opacity=1, stroke_color=C_PLACE,
                     stroke_width=3).align_to(body, DOWN)
    sign = Circle(radius=0.3, fill_color=WHITE, fill_opacity=1, stroke_color=C_PLACE, stroke_width=3)
    sign.move_to(body.get_top() + UP * 0.12)
    cross = VGroup(Rectangle(width=0.36, height=0.11), Rectangle(width=0.11, height=0.36)).set_fill(C_BAD, 1)
    cross.set_stroke(width=0).move_to(sign)
    g = VGroup(body, win, door, sign, cross).scale(s)
    g.body, g.door = body, door
    return g


def school(s=1.0):
    body = Rectangle(width=2.6, height=1.3, fill_color="#1E293B", fill_opacity=1, stroke_color=C_PLACE, stroke_width=4)
    roof = Polygon(body.get_corner(UL) + LEFT * 0.15, body.get_corner(UR) + RIGHT * 0.15, body.get_top() + UP * 0.55,
                   fill_color="#334155", fill_opacity=1, stroke_color=C_PLACE, stroke_width=4)
    clock = Circle(radius=0.14, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(body.get_top() + UP * 0.2)
    hands = VGroup(Line(clock.get_center(), clock.get_center() + UP * 0.09), Line(clock.get_center(), clock.get_center() + RIGHT * 0.07)
                   ).set_stroke("#0F172A", 2.5)
    apex = body.get_top() + UP * 0.55
    pole = Line(apex, apex + UP * 0.4, stroke_color="#CBD5E1", stroke_width=3)
    flag = VGroup(*[Rectangle(width=0.4, height=0.08, fill_color=col, fill_opacity=1, stroke_width=0)
                    for col in ("#16A34A", "#FACC15", "#DC2626")]).arrange(DOWN, buff=0)
    flag.next_to(pole.get_end(), RIGHT, buff=0).align_to(pole.get_end(), UP)
    win = windows(body, 2, 4, color="#FDE68A")
    door = Rectangle(width=0.5, height=0.5, fill_color="#0B1220", fill_opacity=1, stroke_color=C_PLACE,
                     stroke_width=3).align_to(body, DOWN)
    g = VGroup(pole, flag, roof, body, win, door, clock, hands).scale(s)
    g.body, g.door = body, door
    g.shift(DOWN * 0.15 * s)
    return g


def mini_bank(s=1.0):
    base = Rectangle(width=0.8, height=0.08, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0)
    cols = VGroup(*[Rectangle(width=0.08, height=0.4, fill_color="#CBD5E1", fill_opacity=1, stroke_width=0)
                    for _ in range(4)]).arrange(RIGHT, buff=0.12).next_to(base, UP, buff=0)
    roof = Polygon([-0.45, 0, 0], [0.45, 0, 0], [0, 0.22, 0], fill_color="#CBD5E1", fill_opacity=1,
                   stroke_width=0).next_to(cols, UP, buff=0)
    return VGroup(base, cols, roof).scale(s)


def mini_factory(s=1.0):
    body = Rectangle(width=0.8, height=0.35, fill_color="#94A3B8", fill_opacity=1, stroke_width=0)
    teeth = VGroup(*[Polygon([0, 0, 0], [0.27, 0, 0], [0, 0.18, 0], fill_color="#94A3B8", fill_opacity=1, stroke_width=0)
                     for _ in range(3)]).arrange(RIGHT, buff=0).next_to(body, UP, buff=0)
    chim = Rectangle(width=0.1, height=0.35, fill_color="#94A3B8", fill_opacity=1, stroke_width=0)
    chim.next_to(body, UP, buff=0).align_to(body, RIGHT).shift(LEFT * 0.04)
    return VGroup(body, teeth, chim).scale(s)


def mini_hosp(s=1.0):
    body = Rectangle(width=0.7, height=0.5, fill_color="#E2E8F0", fill_opacity=1, stroke_width=0)
    cross = VGroup(Rectangle(width=0.24, height=0.08), Rectangle(width=0.08, height=0.24)).set_fill(C_BAD, 1)
    return VGroup(body, cross.set_stroke(width=0).move_to(body)).scale(s)


def role_chip(text, color, size=None):
    t = lat(text, size or M["rfont"], color=BG, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.26, height=t.height + 0.16, fill_color=color,
                           fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def word_tile(letter, word, w=2.0):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=0.56, fill_color=C_CARD, fill_opacity=1,
                           stroke_color=DIM, stroke_width=2.5)
    t = VGroup(lat(letter, 22, color=C_ACCENT, weight=BOLD), lat(word, 22, weight=BOLD)).arrange(RIGHT, buff=0.14)
    if t.width > w - 0.18:
        t.scale_to_fit_width(w - 0.18)
    g = VGroup(box, t.move_to(box))
    g.box = box
    return g


def walk_path(start, end, hops=None, h=0.09):
    d = np.linalg.norm(end - start)
    n = hops or max(2, int(d / 0.45))
    pts = [start + (end - start) * t + UP * h * abs(np.sin(PI * n * t)) for t in np.linspace(0, 1, 12 * n + 1)]
    return VMobject().set_points_as_corners(pts)


class Q02(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · SAT · Q2"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ helpers
    def walk(self, mob, target, **kw):
        return MoveAlongPath(mob, walk_path(mob.get_center(), np.array(target), **kw), rate_func=linear)

    def build_question(self, q, highlight=("________",)):
        card = super().build_question(q, highlight)
        if len(self.q_stem) > 1:   # portrait: split cleanly at the semicolon, never between "____ :" and "School"
            size = L["body"]
            a, b = q["stem"].split(";")
            lines = VGroup(lat(a.strip() + ";", size, weight=BOLD), lat(b.strip(), size, weight=BOLD))
            for ln, src in zip(lines, (a.strip() + ";", b.strip())):
                ln.src = src
            lines.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            fit(lines)
            self.q_hl = VGroup()
            for ln in lines:
                g = find_word(ln, "________")
                if g is not None:
                    g.set_color(C_BAD)
                    self.q_hl.add(g)
            card.submobjects[1] = lines
            self.q_stem = lines
            card.arrange(DOWN, buff=0.3)
            card.move_to(L["cx"] * RIGHT).align_to(UP * L["top"], UP)
        return card

    # ------------------------------------------------------------------ hook
    def beat_hook(self, c, f=1.0):
        s, hx, sx, ty, top, ps, dx = ((1.0, -1.85, 1.45, 4.55, 4.15, 0.95, 0.98) if PORTRAIT else
                                      (1.6, -3.6, 3.6, 3.25, 2.8, 1.4, 1.45))
        title = lat("PHYSICIAN : HOSPITAL  =  ? : SCHOOL", 30 if PORTRAIT else 46, weight=BOLD,
                    t2c={"PHYSICIAN": C_WORK, "HOSPITAL": C_PLACE, "SCHOOL": C_PLACE, "?": C_WORK})
        fit(title)
        title.move_to(L["cx"] * RIGHT + UP * (4.85 if PORTRAIT else ty))
        extra = VGroup()
        if PORTRAIT:   # the analogy as two rows: physician : hospital / ? : school (fills the tall frame)
            ps = 1.25
            h = hospital(1.05).move_to(RIGHT * 1.0 + UP * 2.7)
            sc = school(1.05).move_to(RIGHT * 1.0 + DOWN * 0.45)
            px = -2.25
            dest = [px, h.body.get_center()[1], 0]
            myst = person("mystery", ps).move_to([px, sc.body.get_center()[1], 0])
            extra = VGroup(*[lat(":", 64, weight=BOLD).move_to([-1.15, y_, 0]) for y_ in (dest[1], myst.get_y())])
            foot = dest[1]
            doc = person("physician", ps).move_to([L["cx"] - 4.6, dest[1], 0])
        else:
            sc = school(s).move_to(RIGHT * sx).align_to(UP * top, UP)
            h = hospital(s).move_to(RIGHT * hx)
            h.shift(UP * (sc.body.get_bottom()[1] - h.body.get_bottom()[1]))
            foot = h.body.get_bottom()[1] - 0.55 * ps
            dest = [hx, foot, 0]
            doc = person("physician", ps).move_to(RIGHT * (L["cx"] - 4.5) + UP * foot)
            myst = person("mystery", ps).move_to(RIGHT * (sx - 0.05) + UP * foot)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(h, shift=UP * 0.2), FadeIn(sc, shift=UP * 0.2), FadeIn(extra),
                  run_time=c.t(0.14 * f))
        self.add(doc)
        self.play(self.walk(doc, dest), run_time=c.t(0.2 * f))
        self.sfx("pop", -8)
        self.play(FadeIn(myst, scale=0.4), run_time=c.t(0.06 * f))
        self.hook = VGroup(title, h, sc, doc, myst, extra)
        self.hook_parts = dict(h=h, sc=sc, myst=myst, foot=foot, sx=sx, ps=ps, dx=dx)
        if f < 1.0:
            return
        # the two candidates the narrator names pop up beside the school
        self.beat_hook_cands(c, self.at(c, "ስቱደንት"), self.at(c, "ቲቸር"))
        self.play(Wiggle(myst, scale_value=1.25), run_time=c.left(0.6))

    def beat_hook_cands(self, c, t1, t2, rt=0.35):
        P = self.hook_parts
        f = 24 if PORTRAIT else 26
        if PORTRAIT:   # below the school row; they walk up to its door
            st = person("student", 1.0).move_to([-2.75, -2.2, 0])
            te = person("teacher", 1.0).move_to([0.35, -2.2, 0])
            ls = lat("Student?", f, color=C_SERVED, weight=BOLD).next_to(st, RIGHT, buff=0.1)
            lt = lat("Teacher?", f, color=C_WORK, weight=BOLD).next_to(te, RIGHT, buff=0.1)
        else:
            st = person("student", P["ps"]).move_to(RIGHT * (P["sx"] - P["dx"]) + UP * P["foot"])
            te = person("teacher", P["ps"]).move_to(RIGHT * (P["sx"] + P["dx"]) + UP * P["foot"])
            ls = lat("Student?", f, color=C_SERVED, weight=BOLD).next_to(st, DOWN, buff=0.08)
            lt = lat("Teacher?", f, color=C_WORK, weight=BOLD).next_to(te, DOWN, buff=0.08)
        c.until(t1)
        self.sfx("pop", -10)
        self.play(FadeIn(st, shift=UP * 0.3), FadeIn(ls), run_time=rt)
        c.until(t2)
        self.sfx("pop", -10)
        self.play(FadeIn(te, shift=UP * 0.3), FadeIn(lt), run_time=rt)
        self.cands = VGroup(st, te)
        self.cand_lbls = VGroup(ls, lt)
        self.hook.add(st, te)

    def beat_hook2(self, c, quick=False):
        """both candidates walk into the school: being found there is not the test."""
        P = self.hook_parts
        if quick:
            self.beat_hook_cands(c, 0, 0, rt=0.25)
        st, te = self.cands
        door = P["sc"].door.get_center()
        rt = 0.7 if quick else c.t(0.22)
        self.play(self.walk(st, door + LEFT * 0.35 + DOWN * 0.1), self.walk(te, door + RIGHT * 0.35 + DOWN * 0.1),
                  FadeOut(self.cand_lbls), P["myst"].animate.set_opacity(0.25), run_time=rt)
        oks = VGroup(*[check_mark(r=0.13).next_to(p, UP, buff=0.04) for p in (st, te)])
        self.sfx("pop", -12)
        self.play(FadeIn(oks, scale=0.5), run_time=0.3)
        c.until(self.at(c, "ወጥመዱ"))
        ring = SurroundingRectangle(VGroup(st, te, oks), color=C_BAD, buff=0.12, corner_radius=0.15, stroke_width=5)
        stamp = am("ወጥመድ!", 40 if PORTRAIT else 48, color=C_BAD, weight=BOLD).next_to(ring, DOWN, buff=0.15).rotate(0.1)
        self.sfx("boing", -10)
        self.play(Create(ring), FadeIn(stamp, scale=1.6), run_time=0.45)
        self.play(Wiggle(stamp), run_time=max(1 / 30, c.left(0.7)))
        self.hook.add(oks, ring, stamp)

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
        c.until(self.at(c, "ተማሪ"))
        sc = school(0.2)
        st = person("student", 0.42)
        chip = self.row_chip(3, [st, lat("in", 22, color=INK, weight=BOLD), sc,
                                 check_mark(r=0.13)], color=C_ACC)
        self.sfx("pop", -10)
        self.play(FadeIn(chip, shift=LEFT * 0.2), run_time=0.45)
        c.until(self.at(c, "ግን"))
        q = lat("?", 46, color=C_BAD, weight=BOLD).next_to(chip, LEFT, buff=0.2)
        self.sfx("boing", -12)
        self.play(FadeIn(q, scale=0.4), chip[1][-1].animate.set_opacity(0.25), run_time=0.4)
        self.play(Wiggle(q), Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.6))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("not WHERE they are — WHAT they do there", 30, color=DIM)
        fit(sub)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the role lab
    def build_lab(self):
        s, f = M["bs"], M["font"]
        self.sch = school(s).move_to(RIGHT * M["sx"]).align_to(UP * (M["banner2"] - 0.25), UP)
        bb = self.sch.body.get_bottom()[1]
        self.hosp = hospital(s).move_to(RIGHT * M["hx"])
        self.hosp.shift(UP * (bb - self.hosp.body.get_bottom()[1]))
        M["lbl_y"] = bb - 0.22
        M["slot_y"] = bb - 0.42 - M["sh"] / 2
        M["role_y"] = M["slot_y"] - M["sh"] / 2 - 0.2
        M["piv"] = (M["pivx"], (bb + M["piv_dy"]) if not PORTRAIT else (M["role_y"] + M["piv_dy"]))
        M["by"] = bb
        self.hlbl = lat("HOSPITAL", f, color=C_PLACE, weight=BOLD).move_to(RIGHT * M["hx"] + UP * M["lbl_y"])
        self.slbl = lat("SCHOOL", f, color=C_PLACE, weight=BOLD).move_to(RIGHT * M["sx"] + UP * M["lbl_y"])

        def slots(x):
            out = []
            for dx, col, txt in ((-M["soff"], C_WORK, "WORKS"), (M["soff"], C_SERVED, "is SERVED")):
                box = RoundedRectangle(corner_radius=0.14, width=M["sw"], height=M["sh"], stroke_color=col,
                                       stroke_width=3.5, fill_color=col, fill_opacity=0.08)
                box = VGroup(DashedVMobject(box, num_dashes=30), box.copy().set_stroke(opacity=0))
                box.move_to(RIGHT * (x + dx) + UP * M["slot_y"])
                lab = lat(txt, M["rfont"], color=col, weight=BOLD).move_to(RIGHT * (x + dx) + UP * M["role_y"])
                out.append(VGroup(box, lab))
            return out
        self.h_work, self.h_srv = slots(M["hx"])
        self.s_work, self.s_srv = slots(M["sx"])
        self.blank_q = lat("?", 40 if PORTRAIT else 50, color=C_WORK, weight=BOLD).move_to(self.s_work[0])
        ps = M["ps"]
        self.doc = person("physician", ps)
        self.pat = person("patient", ps)
        self.doc_home, self.pat_home = self.h_work[0].get_center(), self.h_srv[0].get_center()
        # bridge sentences
        long_ = not PORTRAIT
        t1 = ("A PHYSICIAN is the professional who WORKS in a HOSPITAL" if long_ else "A PHYSICIAN WORKS in a HOSPITAL")
        t2 = ("A ____ is the professional who WORKS in a SCHOOL" if long_ else "A ____ WORKS in a SCHOOL")
        cmap = {"PHYSICIAN": C_WORK, "WORKS": C_MATCH, "HOSPITAL": C_PLACE, "SCHOOL": C_PLACE, "____": C_WORK,
                "TEACHER": C_WORK}
        self.line1 = fit(lat(t1, f, weight=BOLD, t2c=cmap)).move_to(L["cx"] * RIGHT + UP * M["banner"])
        self.line2 = fit(lat(t2, f, weight=BOLD, t2c=cmap)).move_to(L["cx"] * RIGHT + UP * M["banner2"])
        self.line2b = fit(lat(t2.replace("____", "TEACHER"), f, weight=BOLD, t2c=cmap)).move_to(self.line2)
        # option tray
        self.tray = VGroup(*[word_tile(L_, w, M["tw"]) for L_, w in WORDS.items()]).arrange(RIGHT, buff=0.1 if PORTRAIT else 0.2)
        fit(self.tray)
        self.tray.move_to(L["cx"] * RIGHT + UP * M["tray_y"])
        self.tray_home = [t.get_center() for t in self.tray]
        self.build_balance()

    def build_balance(self):
        P = np.array([M["piv"][0], M["piv"][1], 0])
        hb, hang = M["beam"], M["hang"]
        self.tilt = ValueTracker(0.0)
        self.bal_op = ValueTracker(0.0)
        self.pans = {"L": None, "R": None}
        col = ValueTracker(0)   # 0 dim, 1 green (match)
        self.beam_col = col

        def end(side):
            a = self.tilt.get_value()
            v = (LEFT if side == "L" else RIGHT) * hb
            return P + rotate_vector(v, a)

        def draw():
            cc = interpolate_color(ManimColor("#CBD5E1"), ManimColor(C_MATCH), col.get_value())
            beam = Line(end("L"), end("R"), stroke_color=cc, stroke_width=8)
            g = VGroup(beam)
            for sd in ("L", "R"):
                e = end(sd)
                bowl_c = e + DOWN * hang
                w = 0.55 if PORTRAIT else 0.62
                bowl = Arc(radius=w, start_angle=PI, angle=PI, arc_center=bowl_c + UP * 0.0, stroke_color=cc,
                           stroke_width=6).stretch(0.35, 1).move_to(bowl_c + DOWN * 0.1)
                g.add(Line(e, bowl.get_corner(UL), stroke_color=DIM, stroke_width=2),
                      Line(e, bowl.get_corner(UR), stroke_color=DIM, stroke_width=2), bowl)
            g.add(Dot(P, radius=0.08, color=cc))
            return g.set_opacity(self.bal_op.get_value())
        post = Line(P, P + DOWN * (hang + 0.55), stroke_color="#CBD5E1", stroke_width=7)
        base = Polygon(post.get_end() + LEFT * 0.45, post.get_end() + RIGHT * 0.45, post.get_end() + UP * 0.22,
                       fill_color="#475569", fill_opacity=1, stroke_width=0)
        self.balance_static = VGroup(post, base)
        self.balance_dyn = always_redraw(draw)
        self.balance = VGroup(self.balance_static, self.balance_dyn)
        self.pan_top = lambda sd: end(sd) + DOWN * (hang - 0.02)

    def put_pan(self, side, chip, rt=0.4, src=None):
        """place a role chip in a pan (it then follows the beam). Returns the animations' run."""
        old = self.pans[side]
        chip.add_updater(lambda m: m.move_to(self.pan_top(side) + UP * m.height / 2))
        chip.update()
        anims = []
        if src is not None:
            ghost = src.copy()
            self.add(ghost)
            anims.append(ghost.animate.move_to(chip).set_opacity(0))
            self.ghosts = getattr(self, "ghosts", VGroup())
            self.ghosts.add(ghost)
        if old is not None:
            anims.append(FadeOut(old, shift=UP * 0.2))
        anims.append(FadeIn(chip, scale=0.6))
        self.play(*anims, run_time=rt)
        if src is not None:
            self.remove(ghost)
        if old is not None:
            self.remove(old)
        self.pans[side] = chip

    def tip_to(self, a, rt=0.9, rf=None):
        self.play(self.tilt.animate.set_value(a), run_time=rt, rate_func=rf or rate_functions.ease_out_back)

    # ---- hospital story
    def beat_hosp(self, c):
        self.build_lab()
        self.play(FadeIn(self.hosp, shift=UP * 0.2), run_time=c.t(0.12))
        y = self.hosp.body.get_bottom()[1] - 0.05
        self.pat.move_to(RIGHT * (L["cx"] - config.frame_width / 2 - 0.5) + UP * y)
        self.doc.move_to(self.pat)
        self.add(self.pat, self.doc)
        gap = 0.42 if PORTRAIT else 0.6
        # both walk in while the narrator speaks; each arrives on its own word
        self.play(self.walk(self.pat, [M["hx"] + gap, y, 0]), run_time=c.run_until(max(c.elapsed + 0.8, self.at(c, "ታካሚው"))))
        tp = lat("patient", M["rfont"], color=C_SERVED, weight=BOLD).next_to(self.pat, UP, buff=0.06)
        self.sfx("pop", -12)
        self.play(FadeIn(tp, shift=DOWN * 0.1), run_time=0.25)
        self.play(self.walk(self.doc, [M["hx"] - gap, y, 0]), run_time=c.run_until(max(c.elapsed + 0.8, self.at(c, "ሐኪሙ"))))
        td = lat("physician", M["rfont"], color=C_WORK, weight=BOLD).next_to(self.doc, UP, buff=0.06)
        self.sfx("pop", -12)
        self.play(FadeIn(td, shift=DOWN * 0.1), run_time=0.25)
        self.name_tags = VGroup(td, tp)
        self.play(Indicate(self.doc, scale_factor=1.15), Indicate(self.pat, scale_factor=1.15), run_time=c.left(0.6))

    def beat_roles(self, c):
        self.play(FadeOut(self.name_tags), FadeIn(self.h_work[0]), FadeIn(self.h_srv[0]), run_time=c.t(0.08))
        self.play(self.walk(self.doc, self.doc_home, hops=3), run_time=c.t(0.14))
        self.sfx("pop", -10)
        self.play(Write(self.h_work[1]), self.h_work[0][1].animate.set_fill(opacity=0.22), run_time=c.t(0.1))
        c.until(self.at(c, "ታካሚው"))
        self.play(self.walk(self.pat, self.pat_home, hops=3), run_time=c.t(0.14))
        self.sfx("pop", -10)
        self.play(Write(self.h_srv[1]), self.h_srv[0][1].animate.set_fill(opacity=0.22), FadeIn(self.hlbl),
                  run_time=c.t(0.1))
        # "serves": a "+" of care travels from the physician to the patient, and the plaster disappears
        c.until(self.at(c, "አገልግሎቱን"))
        care = VGroup(Circle(radius=0.15, fill_color=WHITE, fill_opacity=1, stroke_color=C_WORK, stroke_width=3),
                      VGroup(Rectangle(width=0.18, height=0.06), Rectangle(width=0.06, height=0.18)).set_fill(C_BAD, 1)
                      .set_stroke(width=0)).move_to(self.doc)
        path = ArcBetweenPoints(self.doc.get_center(), self.pat.get_center(), angle=-1.3)
        self.add(care)
        self.play(MoveAlongPath(care, path), run_time=0.6)
        self.sfx("sparkle", -12)
        self.play(FadeOut(care, scale=1.6), self.pat[4].animate.set_opacity(0), Flash(self.pat, color=C_SERVED, line_length=0.2),
                  run_time=0.4)
        self.serve_arc = VGroup()
        self.play(Indicate(self.h_work[1], color=C_WORK, scale_factor=1.3), run_time=c.left(0.6))

    def beat_bridge(self, c, quick=False):
        if not quick:
            c.until(self.at(c, "ፊዚሺያን"))
            self.sfx("whoosh", -12)
            self.play(FadeOut(self.serve_arc), Write(self.line1), run_time=c.t(0.25))
        self.add(self.balance_dyn)
        self.play(FadeIn(self.balance_static), self.bal_op.animate.set_value(1), run_time=0.4 if quick else c.t(0.08))
        self.put_pan("L", role_chip("WORKS", C_WORK), rt=0.35 if quick else 0.5, src=self.h_work[1])
        self.tip_to(0.18, rt=0.45 if quick else 0.8)
        if not quick:
            self.play(Indicate(self.line1, color=C_MATCH, scale_factor=1.05), run_time=c.left(0.6))

    def beat_school(self, c, quick=False):
        self.play(FadeIn(self.sch, shift=UP * 0.2), FadeIn(self.slbl), run_time=c.t(0.12) if not quick else 0.3)
        ghosts = VGroup(self.h_work.copy(), self.h_srv.copy())
        self.play(ghosts[0].animate.move_to(self.s_work), ghosts[1].animate.move_to(self.s_srv),
                  run_time=c.t(0.16) if not quick else 0.35)
        self.remove(ghosts)
        self.add(self.s_work, self.s_srv)
        if not quick:
            c.until(self.at(c, "እዚህ"))
        self.sfx("pop", -10)
        self.play(FadeIn(self.blank_q, scale=0.5), Write(self.line2), run_time=c.t(0.15) if not quick else 0.35)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in self.tray], lag_ratio=0.2),
                  run_time=c.t(0.15) if not quick else 0.35)
        if not quick:
            self.play(Indicate(self.blank_q, color=C_WORK, scale_factor=1.5), run_time=c.left(0.6))

    # ---- testing candidates
    def come_out(self, letter, rt=0.35):
        """a person steps out of option tile `letter` and stands at the school door."""
        i = "ABCD".index(letter)
        tile = self.tray[i]
        p = person(KIND[letter], M["ps"]).move_to(tile.get_top() + UP * 0.45)
        tile.save_state()
        self.sfx("pop", -12)
        self.play(FadeIn(p, shift=UP * 0.3), tile.box.animate.set_stroke(C_ACC, width=4), run_time=rt)
        return p

    def reject_tile(self, letter, rt=0.35):
        i = "ABCD".index(letter)
        x = x_mark(r=0.14 if PORTRAIT else 0.17).move_to(self.tray[i].get_corner(UR) + LEFT * 0.12)
        self.play(self.tray[i].animate.set_opacity(0.45), self.tray[i].box.animate.set_stroke(DIM, width=2.5),
                  FadeIn(x, scale=0.5), run_time=rt)

    def mismatch(self, a, rt=0.9):
        cross = x_mark(r=0.2).move_to(np.array([M["piv"][0], M["piv"][1], 0]) + UP * 0.45)
        self.sfx("boing", -10)
        self.play(self.tilt.animate.set_value(a), self.beam_col.animate.set_value(0), FadeIn(cross, scale=0.5),
                  run_time=rt, rate_func=rate_functions.ease_out_elastic)
        return cross

    def beat_testD(self, c, quick=False):
        st = self.come_out("D", rt=0.35 if quick else c.t(0.07))
        self.student = st
        self.play(self.walk(st, self.s_srv[0].get_center()), run_time=0.6 if quick else c.t(0.16))
        self.sfx("pop", -10)
        self.play(self.s_srv[0][1].animate.set_fill(opacity=0.22), Indicate(self.s_srv[1], color=C_SERVED),
                  run_time=0.3 if quick else 0.4)
        if not quick:
            c.until(self.at(c, "ሚዛኑ"))
        self.put_pan("R", role_chip("is SERVED", C_SERVED), rt=0.35 if quick else 0.45, src=self.s_srv[1])
        x = self.mismatch(-0.2, rt=0.6 if quick else 1.0)
        self.reject_tile("D", rt=0.3)
        self.remove(x) if quick else self.play(FadeOut(x), run_time=0.25)
        if not quick:
            self.wait(max(1 / 30, c.left(0.3)))

    def beat_swap(self, c):
        """the gag: patient and student swap buildings — they fit each other's slot perfectly."""
        st, pt = self.student, self.pat
        a, b = st.get_center(), pt.get_center()
        self.sfx("whoosh", -8)
        self.play(st.animate(path_arc=-1.1).move_to(b), pt.animate(path_arc=-1.1).move_to(a), run_time=c.t(0.16))
        self.play(Rotate(st, 0.25), Rotate(pt, -0.25), rate_func=there_and_back, run_time=0.4)
        c.until(self.at(c, "ተማሪው"))
        eq = role_chip("student = patient", C_SERVED, size=M["rfont"] + 2)
        eq.move_to(np.array([M["piv"][0], M["slot_y"] - 0.2, 0]))
        link = VGroup()
        self.sfx("ding", -10)
        self.play(FadeIn(eq, scale=0.6), Flash(st, color=C_SERVED, line_length=0.2), Flash(pt, color=C_SERVED, line_length=0.2),
                  run_time=0.5)
        c.until(self.at(c, "ከሐኪሙ"))
        ne = lat("≠", 56, color=C_BAD, weight=BOLD).next_to(self.doc, UP, buff=0.08)
        self.play(FadeIn(ne, scale=0.5), Wiggle(self.doc, rotation_angle=0.06 * TAU), run_time=0.6)
        # swap back home, keep the pink "=" link
        self.play(st.animate(path_arc=1.1).move_to(a), pt.animate(path_arc=1.1).move_to(b), FadeOut(ne),
                  run_time=max(0.4, c.left(0.6)))
        self.srv_eq = VGroup(link, eq)

    def beat_testAC(self, c):
        sup = self.come_out("A", rt=c.t(0.05))
        adm = self.come_out("C", rt=c.t(0.05))
        door = self.sch.door.get_bottom() + UP * 0.62
        self.play(self.walk(sup, door + LEFT * 0.45), self.walk(adm, door + RIGHT * 0.45), run_time=c.t(0.1))
        c.until(self.at(c, "በባንክም"))
        # they are found at many workplaces
        sites = VGroup(mini_bank(0.9), mini_factory(0.9), mini_hosp(0.9)).arrange(RIGHT, buff=0.45)
        sites.move_to(RIGHT * M["piv"][0] + UP * (M["by"] + 1.85))
        tiny = VGroup()
        for k, site in enumerate(sites):
            for j, kind in enumerate(("supervisor", "admin")):
                tiny.add(person(kind, 0.42).next_to(site, DOWN, buff=0.05).shift(RIGHT * (j - 0.5) * 0.3))
        self.sfx("pop", -12)
        self.play(LaggedStart(*[FadeIn(s_, scale=0.6) for s_ in sites], lag_ratio=0.3), run_time=0.7)
        self.play(LaggedStart(*[TransformFromCopy(sup if k % 2 == 0 else adm, t) for k, t in enumerate(tiny)],
                              lag_ratio=0.12), run_time=0.9)
        c.until(self.at(c, "ያስተዳድራሉ"))
        self.put_pan("R", role_chip("MANAGES", C_MGR), rt=0.45)
        x = self.mismatch(0.1, rt=0.9)
        self.play(FadeOut(VGroup(sites, tiny)), FadeOut(x), sup.animate.set_opacity(0.0), adm.animate.set_opacity(0.0),
                  run_time=0.4)
        self.remove(sup, adm)
        self.reject_tile("A", rt=0.25)
        self.reject_tile("C", rt=0.25)
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_testB(self, c, quick=False):
        te = self.come_out("B", rt=0.25 if quick else c.t(0.07))
        self.play(self.walk(te, self.s_work[0].get_center()), FadeOut(self.blank_q, scale=0.5),
                  run_time=0.55 if quick else c.t(0.16))
        self.sfx("pop", -10)
        self.play(self.s_work[0][1].animate.set_fill(opacity=0.22), Indicate(self.s_work[1], color=C_WORK),
                  TransformMatchingShapes(self.line2, self.line2b), run_time=0.4 if quick else 0.5)
        self.put_pan("R", role_chip("WORKS", C_WORK), rt=0.3 if quick else 0.4, src=self.s_work[1])
        self.sfx("ding", -8)
        self.play(self.tilt.animate.set_value(0), self.beam_col.animate.set_value(1), run_time=0.6 if quick else 0.8,
                  rate_func=rate_functions.ease_out_elastic)
        eq = lat("=", 56, color=C_MATCH, weight=BOLD).move_to(np.array([M["piv"][0], M["piv"][1], 0]) + UP * 0.45)
        chk = check_mark(r=0.14 if PORTRAIT else 0.17).move_to(self.tray[1].get_corner(UR) + LEFT * 0.12)
        self.sfx("sparkle", -10)
        self.play(FadeIn(eq, scale=0.5), FadeIn(chk, scale=0.5), self.tray[1].box.animate.set_stroke(C_MATCH, width=5),
                  Flash(te, color=C_WORK, line_length=0.25), Flash(self.doc, color=C_WORK, line_length=0.25),
                  run_time=0.45 if quick else 0.6)
        self.play(Indicate(VGroup(self.line1, self.line2b), color=C_MATCH, scale_factor=1.04), run_time=max(1 / 30, c.left(0.7)))

    # ------------------------------------------------------------------ after the reveal
    def beat_whynot(self, c):
        st = person("student", 0.42)
        pt = person("patient", 0.42)
        self.beat_why_wrong(c, {
            "A": "ይቆጣጠራል · manages",
            "C": "ያስተዳድራል · manages",
            "D": [st, lat("=", 24, color=INK, weight=BOLD), pt, am("የ patient ጥንድ", 22, color=INK)],
        })
        self.wait(max(1 / 30, c.left(0.3)))

    def beat_tip(self, c):
        f = 32 if PORTRAIT else 36
        body = [am("① ‘እዚያ ይገኛል’ ብቻ አይበቃም", f, weight=BOLD),
                am("② ሚናውን ጠይቁ፦ እዚያ የሚሠራው ማነው?", f, weight=BOLD),
                lat("PHYSICIAN : HOSPITAL  =  WORKS in", f - 4, weight=BOLD,
                    t2c={"PHYSICIAN": C_WORK, "HOSPITAL": C_PLACE, "WORKS in": C_MATCH})]
        g = self.card("የፈተና ምክር · analogy", body)
        box, content = g
        self.sfx("pop", -10)
        self.play(FadeIn(box, scale=0.92), Write(content[0]), run_time=c.t(0.15))
        for marker, b in zip(("ቦታን", "ሚናን", "እዚያ"), content[1:]):
            c.until(self.at(c, marker))
            self.play(FadeIn(b, shift=UP * 0.2), run_time=0.45)
        self.wait(max(1 / 30, c.left(0.3)))


VERDICT = {"A": False, "B": True, "C": False, "D": False}
RECAP = ["መገኘት ብቻ አይበቃም — ሚናው ነው", "PHYSICIAN በ HOSPITAL ይሠራል", "TEACHER በ SCHOOL ይሠራል"]


# =============================================================== YouTube 16:9
class YouTube(Q02):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("________",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.08))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.08))
            c.until(self.at(c, "ፊዚሺያን"))
            self.play(Write(self.q_stem), run_time=c.t(0.35))
            c.until(self.at(c, "ባዶውን"))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.6))
        with self.cue("opts") as c:
            self.beat_opts(c)
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("hosp") as c:
            self.beat_hosp(c)
        with self.cue("roles") as c:
            self.beat_roles(c)
        with self.cue("bridge") as c:
            self.beat_bridge(c)
        with self.cue("school") as c:
            self.beat_school(c)
        with self.cue("testD") as c:
            self.beat_testD(c)
        with self.cue("swap") as c:
            self.beat_swap(c)
        with self.cue("testAC") as c:
            self.beat_testAC(c)
        with self.cue("testB") as c:
            self.beat_testB(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.opts[3][2].set_color(INK)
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
            self.beat_next(c, 3, "NEST : BIRD — ሌላ analogy")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)


# =============================================================== TikTok 9:16
class TikTok(Q02):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, quick=True)
        self.build_question(Q, highlight=("________",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.5), run_time=c.left(0.7))
        with self.cue("opts", subtitle=False) as c:
            self.beat_opts(c)
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bridge") as c:
            self.clear(0.3)
            self.build_lab()
            self.play(FadeIn(self.hosp), FadeIn(self.hlbl), FadeIn(self.h_work), FadeIn(self.h_srv), run_time=0.5)
            self.doc.move_to(self.hosp.door.get_bottom() + UP * 0.3)
            self.pat.move_to(self.doc)
            c.until(self.at(c, "ሐኪሙ"))
            self.play(FadeIn(self.doc, scale=0.5), run_time=0.25)
            self.play(self.walk(self.doc, self.doc_home, hops=3), Write(self.line1), run_time=0.9)
            c.until(self.at(c, "ታካሚው"))
            self.play(FadeIn(self.pat, scale=0.5), run_time=0.2)
            self.play(self.walk(self.pat, self.pat_home, hops=3), run_time=0.6)
            self.beat_bridge(c, quick=True)
            self.beat_school(c, quick=True)
            self.wait(max(1 / 30, c.left(0.3)))
        with self.cue("tt_test") as c:
            self.beat_testD(c, quick=True)
            c.until(self.at(c, "ሱፐርቫይዘርና"))
            ps = [self.come_out(k, rt=0.25) for k in "AC"]
            self.put_pan("R", role_chip("MANAGES", C_MGR), rt=0.35)
            x = self.mismatch(0.1, rt=0.6)
            self.play(FadeOut(VGroup(*ps)), FadeOut(x), run_time=0.3)
            self.reject_tile("A", rt=0.2)
            self.reject_tile("C", rt=0.2)
            c.until(self.at(c, "ቲቸር") - 0.5)
            self.beat_testB(c, quick=True)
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
sys.path.insert(0, str(HERE))
from thumbnails import ThumbTrap as Thumbnail  # noqa: E402,F401
