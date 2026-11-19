"""2017 E.C. Geography · Question 1 — Ethiopia and the SDGs: "progress" is not "done".

No key is published for this paper; best answer chosen = A (see question.md, ⚠️ Answer check).
The animation uses NO statistics: the progress bars are schematic ("ምሳሌያዊ"), with no numbers,
only the two states that matter for the question: "in progress" vs "done".
Facts used on screen (all verifiable, no figures): there are 17 SDGs; poverty in Ethiopia has fallen but
not disappeared; Ethiopia has accepted the Paris Agreement (implementation is ongoing); urban–rural gaps
remain a challenge; access to schooling has expanded across the country.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from qa_kit import *  # noqa: E402,F401,F403  (must come first: sets the 9:16 frame)

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "script.json").read_text())["question"]

# one colour per idea
C_PROG = C_GOOD        # "in progress" / achieved progress — green
C_DONE = C_ACC         # "done" / absolute claim — yellow
C_MAP = "#14532D"      # Ethiopia fill
C_MAPS = "#4ADE80"     # Ethiopia outline
C_TRACK = "#232A38"

SDG_COL = ["#E5243B", "#DDA63A", "#4C9F38", "#C5192D", "#FF3A21", "#26BDE2", "#FCC30B", "#A21942", "#FD6925",
           "#DD1367", "#FD9D24", "#BF8B2E", "#3F7E44", "#0A97D9", "#56C02B", "#00689D", "#19486A"]
# the four goals the options touch, in SDG order: (goal, option letter, short name)
ROWS = [(1, "B", "NO POVERTY"), (4, "A", "QUALITY EDUCATION"), (10, "C", "REDUCED INEQUALITIES"),
        (13, "D", "CLIMATE ACTION")]
ROW_OF = {opt: i for i, (_, opt, _) in enumerate(ROWS)}
# schematic fill levels (no meaning beyond "partway"; never labelled with numbers)
FILL = {"B": 0.55, "A": 0.62, "C": 0.38, "D": 0.45}

# simplified Ethiopia border (lon, lat), clockwise from the north-west
ETH = [(36.5, 14.3), (37.4, 14.5), (38.4, 14.4), (39.1, 14.7), (40.0, 14.5), (40.8, 13.9), (41.6, 13.3),
       (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (42.9, 10.9), (43.6, 9.4), (44.5, 8.9), (46.0, 8.0),
       (47.9, 8.0), (45.0, 5.0), (44.0, 4.9), (42.8, 4.3), (42.0, 4.0), (41.0, 3.9), (40.0, 3.9), (39.5, 3.5),
       (38.7, 3.6), (38.0, 3.6), (37.0, 4.4), (36.0, 4.5), (35.3, 5.4), (35.0, 6.0), (34.6, 6.5), (34.0, 7.2),
       (33.0, 7.8), (33.3, 8.4), (34.1, 8.6), (34.1, 9.5), (34.4, 10.6), (35.0, 11.0), (35.3, 12.0),
       (36.1, 12.7)]
# a few illustrative inland spots for school icons (lon, lat) — schematic, not real locations data
SCHOOL_SPOTS = [(38.7, 9.0), (39.5, 13.4), (37.4, 11.6), (36.8, 7.7), (40.5, 9.6), (38.5, 6.5), (42.1, 9.3),
                (35.6, 9.1), (43.6, 6.6), (39.6, 11.3)]

if PORTRAIT:
    P = dict(panel=np.array([-0.3, 3.85, 0]), map_w=3.3, rows_y=[1.6, 0.45, -0.7, -1.85], x_letter=-3.2,
             tile=0.72, x_bar=-1.85, bar_w=4.5, name=19, status=19, bar_h=0.26)
else:
    P = dict(panel=np.array([-4.6, 0.35, 0]), map_w=4.1, rows_y=[2.25, 0.95, -0.35, -1.65], x_letter=-1.85,
             tile=0.92, x_bar=-0.2, bar_w=5.2, name=22, status=22, bar_h=0.3)


def ethiopia(width=None):
    pts = [np.array([lon - 40.5, lat - 9.0, 0]) for lon, lat in ETH]
    poly = Polygon(*pts, fill_color=C_MAP, fill_opacity=1, stroke_color=C_MAPS, stroke_width=4)
    g = VGroup(poly)
    w = width or P["map_w"]
    k = w / poly.width
    poly.scale(k, about_point=ORIGIN)

    def lonlat(lon, lat, poly=poly, k=k, ref=poly.get_center().copy()):
        return poly.get_center() + (np.array([lon - 40.5, lat - 9.0, 0]) * k - ref)
    g.lonlat = lonlat
    return g


def sdg_tile(n, side=1.0, label=True):
    sq = RoundedRectangle(corner_radius=0.08 * side, width=side, height=side, fill_color=SDG_COL[n - 1],
                          fill_opacity=1, stroke_width=0)
    num = lat(str(n), 34 * side * (1 if label else 1.25), color=WHITE, weight=BOLD).move_to(sq)
    return VGroup(sq, num)


def school_icon(s=1.0):
    body = Rectangle(width=0.36, height=0.22, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0)
    roof = Triangle(fill_color="#C5192D", fill_opacity=1, stroke_width=0).stretch_to_fit_width(0.44).stretch_to_fit_height(0.15)
    roof.next_to(body, UP, buff=0)
    return VGroup(body, roof).scale(s).set_z_index(5)


def paper_doc(s=1.0):
    page = RoundedRectangle(corner_radius=0.08, width=1.7, height=2.1, fill_color="#F8FAFC", fill_opacity=1,
                            stroke_color="#94A3B8", stroke_width=3)
    title = VGroup(lat("PARIS", 26, color="#0F172A", weight=BOLD), lat("AGREEMENT", 18, color="#0F172A", weight=BOLD)
                   ).arrange(DOWN, buff=0.05).move_to(page.get_top() + DOWN * 0.45)
    lines = VGroup(*[Line(LEFT * 0.6, RIGHT * (0.6 - 0.25 * (i % 2)), color="#94A3B8", stroke_width=3)
                     for i in range(4)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT).next_to(title, DOWN, buff=0.22)
    globe = Circle(radius=0.16, color="#3F7E44", stroke_width=3).next_to(lines, DOWN, buff=0.12).shift(RIGHT * 0.45)
    return VGroup(page, title, lines, globe).scale(s)


def seesaw(s=1.0):
    """urban vs rural on a tipped seesaw: an analogy for inequality, no numbers."""
    piv = Triangle(fill_color="#64748B", fill_opacity=1, stroke_width=0).scale(0.3)
    beam = Line(LEFT * 1.6, RIGHT * 1.6, color=INK, stroke_width=6).next_to(piv, UP, buff=0)
    beam.rotate(-12 * DEGREES)
    city = VGroup(*[Rectangle(width=0.22, height=h, fill_color="#38BDF8", fill_opacity=1, stroke_width=0)
                    for h in (0.55, 0.8, 0.45)]).arrange(RIGHT, buff=0.04, aligned_edge=DOWN)
    hut = VGroup(Circle(radius=0.2, fill_color="#D97706", fill_opacity=1, stroke_width=0),
                 Triangle(fill_color="#92400E", fill_opacity=1, stroke_width=0).scale(0.28))
    hut[1].next_to(hut[0], UP, buff=-0.12)
    city.next_to(beam.get_end(), UP, buff=0.02).shift(LEFT * 0.25)
    hut.next_to(beam.get_start(), UP, buff=0.02).shift(RIGHT * 0.25)
    lc = am("ከተማ", 22, color="#38BDF8").next_to(city, UP, buff=0.1)
    lr = am("ገጠር", 22, color="#D97706").next_to(hut, UP, buff=0.1)
    return VGroup(piv, beam, city, hut, lc, lr).scale(s)


class Row(VGroup):
    """[letter] [SDG tile] name ......... status / [====bar====|done]"""

    def __init__(self, goal, letter, name):
        super().__init__()
        y = P["rows_y"][ROW_OF[letter]]
        self.letter_s = letter
        self.v = ValueTracker(0)
        disc = Circle(radius=0.24 if PORTRAIT else 0.27, fill_color=C_CARD, fill_opacity=1, stroke_color=DIM,
                      stroke_width=3)
        self.letter = VGroup(disc, lat(letter, 22 if PORTRAIT else 24, weight=BOLD, color=C_ACCENT).move_to(disc))
        self.letter.move_to([P["x_letter"], y, 0])
        self.tile = sdg_tile(goal, P["tile"]).next_to(self.letter, RIGHT, buff=0.14 if PORTRAIT else 0.2)
        x0, W, h = P["x_bar"], P["bar_w"], P["bar_h"]
        by = y - 0.17
        self.track = RoundedRectangle(corner_radius=h / 2, width=W, height=h, fill_color=C_TRACK, fill_opacity=1,
                                      stroke_color="#3B4252", stroke_width=2).move_to([x0 + W / 2, by, 0])
        self.bar_col = C_PROG

        def mk():
            w = max(0.02, W * self.v.get_value())
            return RoundedRectangle(corner_radius=min(h / 2, w / 2), width=w, height=h * 0.8,
                                    fill_color=self.bar_col, fill_opacity=1, stroke_width=0
                                    ).move_to([x0 + w / 2, by, 0]).set_z_index(3)
        self.bar = always_redraw(mk).set_z_index(3)
        self.track.set_z_index(2)
        self.flag = VGroup(DashedLine([x0 + W, by - h * 0.9, 0], [x0 + W, by + h * 0.9, 0], color=DIM,
                                      stroke_width=2, dash_length=0.05))
        self.name = lat(name, P["name"], color=INK, weight=BOLD).next_to(self.track, UP, buff=0.1, aligned_edge=LEFT)
        self.status = VGroup()
        self.add(self.letter, self.tile, self.track, self.bar, self.flag, self.name)

    def status_lbl(self, text, color, maker=lat):
        t = maker(text, P["status"], color=color, weight=BOLD)
        return t.next_to(self.track, UP, buff=0.1).align_to(self.track, RIGHT)

    def mark_letter(self, color):
        return self.letter[0].animate.set_stroke(color, width=5).set_fill(color, opacity=0.25)


VERDICT = {"A": True, "B": False, "C": False, "D": False}


class Q01(QAScene):
    EPISODE = HERE
    BADGE = "EUEE 2017 E.C. · Geography · Q1"
    CHANNEL = "ማትሪክ በዓይን"
    TAGLINE = "Matric Q&A you can SEE · EUEE prep"

    # ------------------------------------------------------------------ hook: "eradicated once and for all?"
    def beat_hook(self, c, f=1.0):
        title = am("ድህነት — ለአንዴና ለመጨረሻ?", L["title"] - 14, weight=BOLD).to_edge(UP, buff=1.4 if PORTRAIT else 0.6)
        fit(title).set_x(L["cx"])
        eth = ethiopia(3.0 if PORTRAIT else 2.5).move_to(L["cx"] * RIGHT + UP * (1.2 if PORTRAIT else 1.15))
        lbl = am("ኢትዮጵያ", 26, color=C_MAPS).move_to(eth)
        W = 4.6 if PORTRAIT else 6.0
        tile = sdg_tile(1, 0.8)
        track = RoundedRectangle(corner_radius=0.17, width=W, height=0.34, fill_color=C_TRACK, fill_opacity=1,
                                 stroke_color="#3B4252", stroke_width=2)
        row = VGroup(tile, track).arrange(RIGHT, buff=0.25).next_to(eth, DOWN, buff=0.4 if not PORTRAIT else 0.55).set_x(L["cx"])
        v = ValueTracker(0)
        x0 = track.get_left()[0]

        def mk():
            w = max(0.02, W * v.get_value())
            return RoundedRectangle(corner_radius=min(0.14, w / 2), width=w, height=0.27, fill_color=C_DONE,
                                    fill_opacity=1, stroke_width=0).move_to([x0 + w / 2, track.get_y(), 0])
        bar = always_redraw(mk)
        done = lat("DONE?", 40, color=C_DONE, weight=BOLD)
        if PORTRAIT:
            done.next_to(track, DOWN, buff=0.25).align_to(track, RIGHT)
        else:
            done.next_to(track, RIGHT, buff=0.3)
        self.sfx("whoosh", -8)
        self.play(FadeIn(title, shift=DOWN * 0.3), DrawBorderThenFill(eth[0]), FadeIn(lbl), run_time=c.t(0.25 * f))
        self.add(bar)
        self.play(FadeIn(row), run_time=c.t(0.08 * f))
        self.play(v.animate.set_value(1), run_time=c.t(0.35 * f), rate_func=smooth)
        self.sfx("pop", -8)
        self.play(FadeIn(done, scale=0.5), run_time=c.t(0.1 * f))
        self.play(Wiggle(done), run_time=c.left(0.5) if f == 1.0 else c.t(0.08))
        bar.clear_updaters()
        self.hook = VGroup(title, eth, lbl, row, bar, done)
        self.hook_bar = (row, bar, done, track)

    def beat_hook2(self, c, f=1.0):
        """progress ≠ done: two bars."""
        row, bar, done, track = self.hook_bar
        W = track.width
        part = RoundedRectangle(corner_radius=0.14, width=W * 0.55, height=0.27, fill_color=C_PROG, fill_opacity=1,
                                stroke_width=0)
        t2 = track.copy()
        part.move_to(t2.get_left() + RIGHT * (W * 0.55 / 2))
        p_row = VGroup(t2, part).next_to(track, DOWN, buff=0.9 if PORTRAIT else 0.6)
        lp = lat("in progress", 34, color=C_PROG, weight=BOLD)
        ne = MathTex(r"\neq", font_size=90, color=INK).move_to((track.get_center() + p_row.get_center()) / 2)
        if not PORTRAIT:
            lp.next_to(p_row, RIGHT, buff=0.3)
            ne.set_x(row[0].get_left()[0] - 0.7)
        else:
            lp.next_to(p_row, DOWN, buff=0.2).align_to(p_row, LEFT)
            ne.move_to(VGroup(done, p_row).get_center()).set_x(L["cx"] - 1.2).scale(0.8)
        self.play(FadeOut(self.hook[0]), self.hook[1:3].animate.set_opacity(0.35), run_time=c.t(0.1 * f))
        self.play(FadeIn(t2), GrowFromEdge(part, LEFT), run_time=c.t(0.25 * f))
        self.play(FadeIn(lp, shift=UP * 0.2), run_time=c.t(0.12 * f))
        self.sfx("pop", -8)
        self.play(Write(ne), done.animate.set_color(C_DONE), run_time=c.t(0.15 * f))
        self.play(Indicate(ne, color=C_BAD, scale_factor=1.3), run_time=c.left(0.6) if f == 1.0 else c.t(0.1))
        self.hook.add(t2, part, lp, ne)

    # ------------------------------------------------------------------ question
    def beat_trap(self, c):
        B = self.opts[1]
        w = self.phrase(B, "once and for all")
        if not len(w):
            w = self.phrase(B, "Eradication")
        u = Underline(w, color=C_DONE, stroke_width=5, buff=0.04)
        q = lat("?", 34, color=C_DONE, weight=BOLD).move_to(B[0].get_right() + LEFT * 0.45)
        self.play(B[0].animate.set_stroke(C_DONE, width=5), run_time=c.t(0.15))
        c.until(c.onset(1, 0.45) - 0.1)
        self.play(w.animate.set_color(C_DONE), Create(u), run_time=c.t(0.15))
        self.play(FadeIn(q, scale=0.4), Wiggle(w), run_time=c.left(0.6))

    def beat_lab_intro(self, c):
        lab = am("ሙከራ", 72, weight=BOLD, color=C_ACCENT)
        sub = lat("progress or done?", 32, color=DIM)
        g = VGroup(lab, sub).arrange(DOWN, buff=0.25).move_to(L["cx"] * RIGHT + UP * 0.5)
        self.play(FadeIn(lab, scale=1.3), FadeIn(sub), run_time=c.t(0.35))
        self.play(FadeOut(g), run_time=c.left(0.5))

    # ------------------------------------------------------------------ the 17 goals
    def beat_tiles(self, c):
        side = 0.62 if PORTRAIT else 0.78
        tiles = VGroup(*[sdg_tile(n, side) for n in range(1, 18)])
        cols = 5 if PORTRAIT else 9
        tiles.arrange_in_grid(cols=cols, buff=0.12).move_to(L["cx"] * RIGHT + UP * (1.6 if PORTRAIT else 0.6))
        head = lat("SDGs · 17 goals", 36, color=INK, weight=BOLD).next_to(tiles, UP, buff=0.4)
        self.play(FadeIn(head, shift=DOWN * 0.2), run_time=c.t(0.1))
        self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in tiles], lag_ratio=0.08), run_time=c.t(0.35))
        c.until(c.onset(1, 0.5) - 0.1)
        keep = [g - 1 for g, _, _ in ROWS]
        self.sfx("pop", -10)
        self.play(*[tiles[i].animate.set_opacity(0.15) for i in range(17) if i not in keep],
                  *[tiles[i].animate.scale(1.15) for i in keep], run_time=c.t(0.15))
        tags = VGroup(*[lat(opt, 24, color=C_ACCENT, weight=BOLD).next_to(tiles[g - 1], DOWN, buff=0.08)
                        for g, opt, _ in ROWS])
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tags], lag_ratio=0.3), run_time=c.left(0.6))
        self.grid, self.grid_head, self.grid_tags = tiles, head, tags

    def build_rows(self):
        self.rows = [Row(g, opt, name) for g, opt, name in ROWS]
        self.eth = ethiopia().move_to(P["panel"])
        self.eth_lbl = am("ኢትዮጵያ", 24 if PORTRAIT else 28, color=C_MAPS).move_to(self.eth.lonlat(39.3, 8.4))
        self.done_lbl = lat("done", 16 if PORTRAIT else 18, color=DIM).next_to(self.rows[-1].flag, DOWN, buff=0.06)
        note = am("ምሳሌያዊ · schematic, no data", 16 if PORTRAIT else 18, color=DIM)
        if PORTRAIT:
            note.next_to(self.eth, DOWN, buff=0.12).set_x(L["cx"])
        else:
            note.to_corner(UR, buff=0.3)
        self.note = note

    def beat_bars(self, c, quick=False):
        if not quick:
            self.build_rows()
            # the four highlighted tiles fly into their rows
            moves = [Transform(self.grid[g - 1], r.tile) for (g, _, _), r in zip(ROWS, self.rows)]
            others = [self.grid[i] for i in range(17) if i not in [g - 1 for g, _, _ in ROWS]]
            self.play(*moves, *[FadeOut(o) for o in others], FadeOut(self.grid_head), FadeOut(self.grid_tags),
                      run_time=c.t(0.18))
            for (g, _, _) in ROWS:
                self.remove(self.grid[g - 1])
        rest = [VGroup(r.letter, r.track, r.flag, r.name) for r in self.rows]
        anims = [FadeIn(x) for x in rest]
        if quick:
            anims += [FadeIn(r.tile) for r in self.rows]
        self.add(*self.rows)
        self.play(*anims, DrawBorderThenFill(self.eth[0]), FadeIn(self.eth_lbl), FadeIn(self.note),
                  FadeIn(self.done_lbl), run_time=c.t(0.15 if quick else 0.2))
        if not quick:
            c.until(c.onset(1, 0.45) - 0.1)
        self.play(*[r.v.animate.set_value(FILL[r.letter_s]) for r in self.rows],
                  run_time=c.t(0.12 if quick else 0.25), rate_func=smooth)
        if not quick:
            self.sfx("ding", -14)
            self.play(Indicate(self.done_lbl, color=C_DONE, scale_factor=1.6), run_time=c.left(0.7))

    def set_panel(self, new, rt):
        """swap the illustration in the side panel (map ↔ document ↔ seesaw)."""
        old = getattr(self, "panel_extra", None)
        anims = [FadeIn(new, scale=0.9)] if new is not None else []
        if old is not None:
            anims.append(FadeOut(old))
        if new is not None and old is None:
            anims += [self.eth.animate.set_opacity(0.15), self.eth_lbl.animate.set_opacity(0.15)]
        if new is None:
            anims += [self.eth.animate.set_opacity(1), self.eth_lbl.animate.set_opacity(1)]
        self.play(*anims, run_time=rt)
        self.panel_extra = new

    def focus(self, letter, rt):
        k = ROW_OF[letter]
        self.play(*[VGroup(r.tile, r.track, r.flag, r.name, r.status).animate.set_opacity(1 if i == k else 0.4)
                    for i, r in enumerate(self.rows)], run_time=rt)

    def beat_barB(self, c):
        r = self.rows[ROW_OF["B"]]
        self.focus("B", c.t(0.06))
        r.bar_col = C_DONE
        st = r.status_lbl("DONE?", C_DONE)
        self.play(FadeIn(st), r.v.animate.set_value(1.0), run_time=c.t(0.25), rate_func=smooth)
        self.sfx("pop", -10)
        self.play(Indicate(r.flag, color=C_DONE, scale_factor=1.6), run_time=c.t(0.08))
        c.until(c.onset(2, 0.5) - 0.1)
        self.sfx("wrong", -10)
        st2 = r.status_lbl("in progress", C_PROG)
        r.bar_col = C_PROG
        self.play(r.v.animate.set_value(FILL["B"] + 0.08), FadeOut(st), FadeIn(st2), r.mark_letter(C_BAD),
                  run_time=c.t(0.18))
        self.play(Wiggle(r.letter), run_time=c.left(0.5))
        r.status = st2
        r.add(st2)

    def beat_barD(self, c):
        r = self.rows[ROW_OF["D"]]
        self.focus("D", c.t(0.06))
        doc = paper_doc(0.95 if PORTRAIT else 1.15).move_to(P["panel"])
        self.set_panel(doc, c.t(0.15))
        c.until(c.onset(1, 0.4) - 0.1)
        stamp = VGroup(check_mark(r=0.3), am("ተቀብላዋለች", 22, color=C_GOOD, weight=BOLD)).arrange(RIGHT, buff=0.12)
        if PORTRAIT:
            stamp.next_to(doc, RIGHT, buff=0.15)
        else:
            stamp.next_to(doc, DOWN, buff=0.15)
        self.sfx("pop", -10)
        self.play(FadeIn(stamp, scale=0.6), run_time=c.t(0.12))
        c.until(c.onset(2, 0.7) - 0.1)
        st = r.status_lbl("ongoing", C_ACC)
        self.play(FadeIn(st), r.v.animate.set_value(FILL["D"] + 0.06), r.mark_letter(C_BAD), run_time=c.t(0.15))
        self.play(Indicate(r.flag, color=DIM), run_time=c.left(0.5))
        self.remove(stamp)
        doc.add(stamp)
        r.status = st
        r.add(st)

    def beat_barC(self, c):
        r = self.rows[ROW_OF["C"]]
        self.focus("C", c.t(0.06))
        ss = seesaw(0.85 if PORTRAIT else 1.1).move_to(P["panel"])
        self.set_panel(ss, c.t(0.18))
        c.until(c.onset(2, 0.6) - 0.1)
        st = r.status_lbl("challenge", "#FB923C")
        self.play(FadeIn(st), r.mark_letter(C_BAD), Wiggle(ss[1:4]), run_time=c.left(0.6))
        r.status = st
        r.add(st)

    def beat_barA(self, c):
        r = self.rows[ROW_OF["A"]]
        self.focus("A", c.t(0.06))
        self.set_panel(None, c.t(0.12))
        icons = VGroup(*[school_icon(0.75 if PORTRAIT else 0.95).move_to(self.eth.lonlat(lo, la))
                         for lo, la in SCHOOL_SPOTS])
        self.play(LaggedStart(*[FadeIn(i, scale=0.3) for i in icons], lag_ratio=0.15), run_time=c.t(0.35))
        c.until(c.onset(1, 0.5) - 0.1)
        st = r.status_lbl("progress  ↑", C_PROG)
        self.sfx("sparkle", -10)
        self.play(FadeIn(st), r.v.animate.set_value(FILL["A"] + 0.12), r.mark_letter(C_GOOD), run_time=c.t(0.18))
        self.play(Indicate(st, color=C_PROG, scale_factor=1.2), run_time=c.left(0.6))
        r.status = st
        r.add(st)
        self.icons = icons

    def beat_tt_bars(self, c):
        """TikTok: rows appear, then B / D / C / A resolved on the narrator's four phrases."""
        self.build_rows()
        self.beat_bars(c, quick=True)
        rB, rD, rC, rA = (self.rows[ROW_OF[k]] for k in "BDCA")
        c.until(c.onset(0, 0.0))
        rB.bar_col = C_DONE
        stB = rB.status_lbl("DONE?", C_DONE)
        self.play(rB.v.animate.set_value(1.0), FadeIn(stB), run_time=c.t(0.08))
        rB.bar_col = C_PROG
        stB2 = rB.status_lbl("in progress", C_PROG)
        self.play(rB.v.animate.set_value(FILL["B"]), rB.mark_letter(C_BAD), FadeOut(stB), FadeIn(stB2),
                  run_time=c.t(0.07))
        c.until(c.onset(1, 0.28) - 0.05)
        stD = rD.status_lbl("ongoing", C_ACC)
        self.play(FadeIn(stD), rD.mark_letter(C_BAD), run_time=c.t(0.08))
        c.until(c.onset(2, 0.45) - 0.05)
        stC = rC.status_lbl("challenge", "#FB923C")
        self.play(FadeIn(stC), rC.mark_letter(C_BAD), run_time=c.t(0.08))
        c.until(c.onset(3, 0.62) - 0.05)
        icons = VGroup(*[school_icon(0.7).move_to(self.eth.lonlat(lo, la)) for lo, la in SCHOOL_SPOTS])
        stA = rA.status_lbl("progress  ↑", C_PROG)
        self.sfx("sparkle", -10)
        self.play(LaggedStart(*[FadeIn(i, scale=0.3) for i in icons], lag_ratio=0.1), FadeIn(stA),
                  rA.v.animate.set_value(FILL["A"] + 0.12), rA.mark_letter(C_GOOD), run_time=c.t(0.15))
        self.play(Indicate(stA, color=C_PROG, scale_factor=1.2), run_time=c.left(0.6))

    # ------------------------------------------------------------------ cards
    def key_body(self):
        W = 3.6 if PORTRAIT else 4.4

        def bar(frac, col):
            t = RoundedRectangle(corner_radius=0.13, width=W, height=0.28, fill_color=C_TRACK, fill_opacity=1,
                                 stroke_color="#3B4252", stroke_width=2)
            f = RoundedRectangle(corner_radius=0.11, width=W * frac, height=0.22, fill_color=col, fill_opacity=1,
                                 stroke_width=0).move_to(t.get_left() + RIGHT * (W * frac / 2 + 0.03))
            return VGroup(t, f)
        l1 = VGroup(bar(0.55, C_PROG), am("progress = እየተሻሻለ", 32, color=C_PROG, weight=BOLD)).arrange(RIGHT, buff=0.35)
        l2 = VGroup(bar(1.0, C_DONE), am("done = ተጠናቀቀ", 32, color=C_DONE, weight=BOLD)).arrange(RIGHT, buff=0.35)
        if PORTRAIT:
            l1.arrange(DOWN, buff=0.15)
            l2.arrange(DOWN, buff=0.15)
        l3 = MathTex(r"\text{progress} \;\neq\; \text{done}", font_size=48, color=INK)
        return [l1, l2, l3]

    def tip_body(self):
        words = VGroup(*[lat(w, 34 if PORTRAIT else 36, color=C_BAD, weight=BOLD)
                         for w in ("once and for all", "always", "completely", "never")])
        words.arrange_in_grid(rows=2, buff=(0.6, 0.25))
        strikes = VGroup(*[Line(w.get_left(), w.get_right(), color=WHITE, stroke_width=4) for w in words])
        return [VGroup(words, strikes), am("ፍፁም ቃላት → መጀመሪያ አስወግዱ", 34, weight=BOLD)]

    def honest_body(self):
        return [am("ጥያቄው ትንሽ አሻሚ ነው", 34, weight=BOLD),
                am("access ↑ (ተስፋፍቷል)  ·  quality = ገና challenge", 28, color=C_PROG),
                am("ከአራቱ በጣም የሚደገፈው፦ A", 34, color=C_ACC, weight=BOLD)]


# =============================================================== YouTube 16:9
class YouTube(Q01):
    def construct(self):
        with self.cue("hook1") as c:
            self.beat_hook(c)
        with self.cue("hook2") as c:
            self.beat_hook2(c)
        with self.cue("intro") as c:
            self.play(FadeOut(self.hook, shift=UP * 0.4), run_time=c.t(0.08))
            self.beat_brand(c)
        self.build_question(Q, highlight=("progress",))
        with self.cue("q1") as c:
            self.play(FadeOut(self.brand, shift=UP * 0.3), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            c.until(c.onset(1, 0.2))
            self.play(Write(self.q_stem), run_time=c.t(0.4))
            self.beat_highlight_word(c, frac=0.3)
        with self.cue("opts", subtitle=False) as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.03 + 0.24 * i) - 0.05)
                self.beat_pop_option(i)
            self.wait(max(0, c.left(0.2)))
        with self.cue("pause") as c:
            self.beat_countdown(c)
        with self.cue("trap") as c:
            self.beat_trap(c)
        with self.cue("lab") as c:
            self.clear(c.t(0.12))
            self.beat_lab_intro(c)
        with self.cue("tiles") as c:
            self.beat_tiles(c)
        with self.cue("bars") as c:
            self.beat_bars(c)
        with self.cue("barB") as c:
            self.beat_barB(c)
        with self.cue("barD") as c:
            self.beat_barD(c)
        with self.cue("barC") as c:
            self.beat_barC(c)
        with self.cue("barA") as c:
            self.beat_barA(c)
        with self.cue("key") as c:
            self.clear(c.t(0.1))
            self.beat_card(c, "ቁልፍ ሃሳብ", self.key_body())
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
        with self.cue("honest") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "ማሳሰቢያ", self.honest_body(), color="#FB923C")
        with self.cue("tip") as c:
            self.clear(c.t(0.08))
            self.beat_card(c, "የፈተና ምክር", self.tip_body())
        with self.cue("next") as c:
            self.clear(c.t(0.08))
            self.beat_next(c, 2, "የማይታደሱ ሀብቶች")
        with self.cue("outro") as c:
            self.clear(c.t(0.08))
            self.beat_outro(c)
        self.wait(0.6)

    def beat_pop_option(self, i):
        self.sfx("pop", -14)
        self.play(FadeIn(self.opts[i], shift=RIGHT * 0.3), run_time=0.3)


# =============================================================== TikTok 9:16
class TikTok(Q01):
    def construct(self):
        with self.cue("hook2") as c:
            self.beat_hook(c, f=0.5)
            self.beat_hook2(c, f=0.4)
        self.build_question(Q, highlight=("progress",))
        with self.cue("tt_q") as c:
            self.play(FadeOut(self.hook), run_time=c.t(0.06))
            self.play(FadeIn(self.q_badge, shift=DOWN * 0.2), run_time=c.t(0.06))
            self.play(Write(self.q_stem), run_time=c.t(0.5))
            self.play(Indicate(self.q_hl, color=C_BAD, scale_factor=1.4), run_time=c.left(0.7))
        with self.cue("opts", subtitle=False) as c:
            for i, row in enumerate(self.opts):
                c.until(c.onset(i, 0.03 + 0.24 * i) - 0.05)
                self.sfx("pop", -14)
                self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.3)
            self.wait(max(0, c.left(0.2)))
        with self.cue("tt_pause") as c:
            self.beat_countdown(c)
        with self.cue("tt_bars") as c:
            self.clear(0.3)
            self.beat_tt_bars(c)
        with self.cue("answer") as c:
            self.clear(c.t(0.08))
            self.beat_answer(c, "A", VERDICT)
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
