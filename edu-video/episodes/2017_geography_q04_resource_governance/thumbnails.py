"""2017 Geography Q4 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a roof on four pillars caving in — the answer is NOT shown, no option is highlighted
  * series identity in the same place every episode: full-width yellow exam band with the red "Q4" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover

The drawing helpers below (pillars, roof, trees, people, the EIA clipboard, the bulldozer) are also used by scenes.py.
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 4, "2017", "good governance"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_PART = "#60A5FA"     # participation
C_TRANS = "#2DD4BF"    # transparency (and the EIA, which makes impacts public before a decision)
C_ACCT = "#FB923C"     # accountability
C_EQ = "#F472B6"       # equity
C_ROOF = "#C7D2FE"     # the roof: good governance
C_TREE, C_TREE_D = "#22A35A", "#15803D"
C_DEAD = "#A16207"     # withered / destroyed nature
C_WATER = "#7DD3FC"
C_MUD = "#92400E"
C_CROWD = "#CBD5E1"
C_GOLD, C_GOLD_D = "#FBBF24", "#B45309"
C_STEEL = "#9CA3AF"
PILLARS = [("Participation", "ተሳትፎ", C_PART), ("Transparency", "ግልጽነት", C_TRANS),
           ("Accountability", "ተጠያቂነት", C_ACCT), ("Equity", "ፍትሐዊነት", C_EQ)]
ROLES = [("farmer", "ገበሬ", "#A3E635"), ("elder", "ሽማግሌ", "#E5E7EB"), ("youth", "ወጣት", "#C084FC"),
         ("official", "ባለሥልጣን", "#94A3B8")]


def bold(text, size, color=WHITE, font=LAT, stroke=10):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY if font == LAT else BOLD)
    return t.set_stroke(BLK, stroke, background=True)


def amb(text, size, color=WHITE, stroke=10):
    return bold(text, size, color, font=AM_FONT, stroke=stroke)


def background(scene, c1="#1E0B5C", c2="#7C2BEA"):
    w, h = config.frame_width, config.frame_height
    bg = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0)
    bg.set_fill(color=[c1, c2], opacity=1).set_sheen_direction(UR)
    rays = VGroup(*[Line(ORIGIN, rotate_vector(RIGHT * 14, a), stroke_width=60, color=WHITE, stroke_opacity=0.035)
                    for a in np.linspace(0, TAU, 18, endpoint=False)]).move_to(RIGHT * w * 0.22)
    scene.add(bg, rays)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ጂኦግራፊ · GEOGRAPHY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    side = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    qb_t = Text(f"Q{QNO}", font=LAT, font_size=84, color=WHITE, weight=HEAVY)
    qb = VGroup(RoundedRectangle(corner_radius=0.2, width=qb_t.width + 0.5, height=qb_t.height + 0.36, fill_color=C_BAD,
                                 fill_opacity=1, stroke_color=BLK, stroke_width=6), qb_t)
    qb_t.move_to(qb[0])
    if portrait:
        row2 = VGroup(side, qb).arrange(RIGHT, buff=0.35)
        content = VGroup(big, row2).arrange(DOWN, buff=0.22)
        content.scale_to_fit_width(min(content.width, w - 1.4))
        bar = RoundedRectangle(corner_radius=0.3, width=w - 0.6, height=content.height + 0.6, fill_color=YEL,
                               fill_opacity=1, stroke_color=BLK, stroke_width=8)
        return VGroup(bar, content.move_to(bar))
    div = Line(UP * 0.6, DOWN * 0.6, color=BLK, stroke_width=6)
    content = VGroup(big, div, side, qb).arrange(RIGHT, buff=0.35)
    content.scale_to_fit_width(min(content.width, w - 0.9))
    bar = Rectangle(width=w + 0.2, height=content.height + 0.5, fill_color=YEL, fill_opacity=1, stroke_width=0)
    edge = Line(bar.get_corner(DL), bar.get_corner(DR), color=BLK, stroke_width=10)
    band = VGroup(bar, edge, content.move_to(bar))
    return band.to_edge(UP, buff=0)


# ---------------------------------------------------------------- icons
def person(color=C_CROWD, s=1.0, crown=False, stroke=None):
    head = Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.2)
    body = RoundedRectangle(corner_radius=0.14, width=0.42, height=0.32, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.15)
    g = VGroup(body, head)
    if crown:
        cr = Polygon([-0.13, 0, 0], [-0.13, 0.12, 0], [-0.065, 0.05, 0], [0, 0.14, 0], [0.065, 0.05, 0],
                     [0.13, 0.12, 0], [0.13, 0, 0], fill_color=C_GOLD, fill_opacity=1, stroke_color=C_GOLD_D,
                     stroke_width=2).next_to(head, UP, buff=0.0)
        g.add(cr)
    return g.scale(s)


def stakeholder(kind, s=1.0, stroke=None):
    """farmer (straw hat) · elder (walking stick) · youth (club badge) · official (tie)."""
    col = dict((k, c) for k, _, c in ROLES)[kind]
    p = person(col, 1.0, stroke=stroke)
    head, body = p[1], p[0]
    if kind == "farmer":
        brim = Ellipse(width=0.5, height=0.08, fill_color="#D6A85C", fill_opacity=1, stroke_width=0
                       ).move_to(head.get_top() + DOWN * 0.04)
        top = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.1, fill_color="#D6A85C", fill_opacity=1,
                               stroke_width=0).next_to(brim, UP, buff=-0.02)
        p.add(brim, top)
    elif kind == "elder":
        p.add(Line(body.get_right() + RIGHT * 0.06 + UP * 0.12, body.get_right() + RIGHT * 0.06 + DOWN * 0.3,
                   color="#B45309", stroke_width=5))
    elif kind == "youth":
        p.add(Star(n=5, outer_radius=0.07, inner_radius=0.03, fill_color=WHITE, fill_opacity=1, stroke_width=0
                   ).move_to(body.get_center() + LEFT * 0.08 + UP * 0.02))
    else:
        p.add(Polygon([-0.05, 0.13, 0], [0.05, 0.13, 0], [0, -0.12, 0], fill_color="#1E293B", fill_opacity=1,
                      stroke_width=0).move_to(body.get_center() + UP * 0.02))
    return p.scale(s)


def tree(h=1.0, color=C_TREE):
    trunk = Rectangle(width=0.12 * h, height=0.38 * h, fill_color="#7C4A1E", fill_opacity=1, stroke_width=0)
    crown = VGroup(Circle(radius=0.3 * h), Circle(radius=0.24 * h).shift(LEFT * 0.2 * h + DOWN * 0.08 * h),
                   Circle(radius=0.24 * h).shift(RIGHT * 0.2 * h + DOWN * 0.08 * h))
    crown.set_fill(color, 1).set_stroke(C_TREE_D, 2)
    crown.next_to(trunk, UP, buff=-0.08 * h)
    return VGroup(trunk, crown)


def forest(n=5, h=1.0, spread=2.4, seed=3):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        k = 0.8 + 0.35 * rng.random()
        t = tree(h * k)
        t.move_to(RIGHT * (i - (n - 1) / 2) * spread / max(n - 1, 1) + UP * (0.15 * rng.random()), aligned_edge=DOWN)
        g.add(t)
    for t in g:
        t.align_to(g, DOWN)
    return g


def river(x0, x1, y, amp=0.12, color=C_WATER, w=16):
    return ParametricFunction(lambda s: np.array([s, y + amp * np.sin(2.2 * s), 0]), t_range=[x0, x1],
                              color=color, stroke_width=w)


def ban(r=0.6, color=C_BAD, w=12):
    ring = Circle(radius=r, stroke_color=color, stroke_width=w)
    slash = Line(ring.point_at_angle(3 * PI / 4), ring.point_at_angle(-PI / 4), color=color, stroke_width=w)
    return VGroup(ring, slash)


def clipboard(color=C_TRANS, s=1.0, ink=WHITE):
    """the EIA check sheet: 'EIA' + ውሃ / ደን / ሕዝብ with empty check boxes. .boxes / .rows for animation."""
    board = RoundedRectangle(corner_radius=0.14, width=2.1, height=2.5, fill_color="#111827", fill_opacity=1,
                             stroke_color=color, stroke_width=5)
    clip = RoundedRectangle(corner_radius=0.06, width=0.8, height=0.22, fill_color=color, fill_opacity=1,
                            stroke_width=0).move_to(board.get_top())
    title = Text("EIA", font=LAT, font_size=40, color=color, weight=HEAVY).next_to(clip, DOWN, buff=0.18)
    rows = VGroup()
    for w in ("ውሃ", "ደን", "ሕዝብ"):
        box = Square(0.28, stroke_color=ink, stroke_width=3)
        t = Text(w, font=AM_FONT, font_size=28, color=ink, weight=BOLD)
        rows.add(VGroup(box, t).arrange(RIGHT, buff=0.18))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(title, DOWN, buff=0.22)
    g = VGroup(board, clip, title, rows)
    g.boxes = VGroup(*[r[0] for r in rows])
    g.rows = rows
    return g.scale(s)


def bulldozer(s=1.0):
    track = RoundedRectangle(corner_radius=0.12, width=1.25, height=0.26, fill_color="#374151", fill_opacity=1,
                             stroke_color="#1F2937", stroke_width=2)
    wheels = VGroup(*[Circle(radius=0.08, fill_color="#6B7280", fill_opacity=1, stroke_width=0) for _ in range(4)]
                    ).arrange(RIGHT, buff=0.16).move_to(track)
    body = RoundedRectangle(corner_radius=0.06, width=0.95, height=0.4, fill_color=C_STEEL, fill_opacity=1,
                            stroke_width=0).next_to(track, UP, buff=0).shift(LEFT * 0.1)
    cab = Rectangle(width=0.38, height=0.36, fill_color="#D1D5DB", fill_opacity=1, stroke_color=C_STEEL,
                    stroke_width=3).next_to(body, UP, buff=0).align_to(body, LEFT).shift(RIGHT * 0.08)
    win = Rectangle(width=0.22, height=0.18, fill_color="#1F2937", fill_opacity=1, stroke_width=0).move_to(cab)
    blade = Polygon([0, 0.45, 0], [0.18, 0.5, 0], [0.22, -0.02, 0], [0, 0, 0], fill_color="#6B7280",
                    fill_opacity=1, stroke_color="#4B5563", stroke_width=2).next_to(track, RIGHT, buff=0.02
                                                                                    ).align_to(track, DOWN)
    return VGroup(track, wheels, body, cab, win, blade).scale(s)


def gate(h=1.1, arm=1.5):
    post = Rectangle(width=0.16, height=h, fill_color="#E5E7EB", fill_opacity=1, stroke_width=0)
    n = 6
    segs = VGroup(*[Rectangle(width=arm / n, height=0.13, fill_color=C_TRANS if i % 2 == 0 else WHITE,
                              fill_opacity=1, stroke_width=0) for i in range(n)]).arrange(RIGHT, buff=0)
    segs.next_to(post, LEFT, buff=0).align_to(post, UP).shift(DOWN * 0.18)
    return VGroup(post, segs)


# ---------------------------------------------------------------- the governance house
class House(VGroup):
    """stylobate + 4 pillars (each 3 stacked drums, so it can crumble) + roof (entablature + pediment).
    Trees stand in the gaps under the roof: the natural resource the governance shelters."""

    def __init__(self, W=5.6, H=2.4, roof_h=1.25, labels=True, am_size=22, en_size=20, **kw):
        super().__init__(**kw)
        self.W, self.H = W, H
        base = RoundedRectangle(corner_radius=0.04, width=W, height=0.2, fill_color="#475569", fill_opacity=1,
                                stroke_width=0)
        step = RoundedRectangle(corner_radius=0.04, width=W + 0.3, height=0.14, fill_color="#334155", fill_opacity=1,
                                stroke_width=0).next_to(base, DOWN, buff=0)
        self.base = VGroup(step, base)
        gap = W / 4
        self.xs = [(-1.5 + i) * gap for i in range(4)]
        self.pillars, self.am_labels = VGroup(), VGroup()
        pw = min(0.52, gap * 0.42)
        for (en, am_t, col), x in zip(PILLARS, self.xs):
            drums = VGroup(*[Rectangle(width=pw, height=H / 3, fill_color=col, fill_opacity=1, stroke_color=BLK,
                                       stroke_width=1.5, stroke_opacity=0.35) for _ in range(3)]).arrange(UP, buff=0)
            flutes = VGroup(*[Line(drums.get_bottom() + RIGHT * dx, drums.get_top() + RIGHT * dx, color=BLK,
                                   stroke_width=2, stroke_opacity=0.22) for dx in (-pw / 4, 0, pw / 4)])
            cap = Rectangle(width=pw + 0.22, height=0.14, fill_color=col, fill_opacity=1, stroke_width=0
                            ).next_to(drums, UP, buff=0)
            foot = cap.copy().next_to(drums, DOWN, buff=0)
            col_g = VGroup(drums, flutes, cap, foot)
            col_g.move_to([x, base.get_top()[1] + col_g.height / 2, 0])
            lbl = Text(en, font=LAT, font_size=en_size, color=BLK, weight=BOLD).rotate(PI / 2)
            if lbl.height > H * 0.9:
                lbl.scale_to_fit_height(H * 0.9)
            if lbl.width > pw * 0.8:
                lbl.scale_to_fit_width(pw * 0.8)
            lbl.move_to(drums)
            p = VGroup(col_g, lbl)
            p.drums, p.flutes, p.cap, p.foot, p.lbl, p.color = drums, flutes, cap, foot, lbl, col
            self.pillars.add(p)
            a = Text(am_t, font=AM_FONT, font_size=am_size, color=col, weight=BOLD)
            if a.width > gap * 0.98:
                a.scale_to_fit_width(gap * 0.98)
            self.am_labels.add(a.next_to(step, DOWN, buff=0.12).set_x(x))
        if not labels:
            self.am_labels = VGroup()
            for p in self.pillars:
                p.remove(p.lbl)
        top = self.pillars[0][0].get_top()[1]
        ent = Rectangle(width=W + 0.25, height=0.24, fill_color=C_ROOF, fill_opacity=1, stroke_width=0
                        ).move_to([0, top + 0.12, 0])
        ped = Polygon([-(W + 0.45) / 2, 0, 0], [(W + 0.45) / 2, 0, 0], [0, roof_h, 0], fill_color="#312E81",
                      fill_opacity=1, stroke_color=C_ROOF, stroke_width=6).next_to(ent, UP, buff=0)
        roof = VGroup(ent, ped)
        if labels:
            t1 = Text("መልካም አስተዳደር", font=AM_FONT, font_size=am_size + 2, color=WHITE, weight=BOLD)
            t2 = Text("GOOD GOVERNANCE", font=LAT, font_size=en_size - 4, color=C_ROOF, weight=BOLD)
            tt = VGroup(t1, t2).arrange(DOWN, buff=0.06)
            maxw = (W + 0.45) * 0.5
            if tt.width > maxw:
                tt.scale_to_fit_width(maxw)
            if tt.height > roof_h * 0.55:
                tt.scale_to_fit_height(roof_h * 0.55)
            tt.move_to(ped.get_bottom() + UP * (0.12 + tt.height / 2))
            roof.add(tt)
        self.roof = roof
        trees = VGroup()
        for k in range(3):
            t = tree(min(0.95, H * 0.42))
            t.move_to([(self.xs[k] + self.xs[k + 1]) / 2, base.get_top()[1], 0], aligned_edge=DOWN)
            trees.add(t)
        self.trees = trees
        self.add(trees, self.base, self.pillars, self.am_labels, roof)

    def rubble(self, i, rng=None):
        """animations: pillar i's drums tumble into a pile at its foot; label/flutes/capital fade."""
        rng = rng or np.random.default_rng(i + 1)
        p = self.pillars[i]
        x = self.xs[i]
        y0 = self.base.get_top()[1]
        anims = []
        offs = [(-0.32, 0.12, 1.35), (0.3, 0.12, -1.45), (0.0, 0.36, 0.25)]
        for d, (dx, dy, a) in zip(p.drums, offs):
            tgt = d.copy().rotate(a).set_opacity(0.55)
            tgt.move_to([x + dx, y0 + dy + 0.0 * rng.random(), 0])
            anims.append(Transform(d, tgt))
        anims += [p.flutes.animate.set_opacity(0), p.lbl.animate.set_opacity(0),
                  p.cap.animate.set_opacity(0.4).shift(DOWN * (self.H - 0.05)).rotate(0.4),
                  p.foot.animate.set_opacity(0.55)]
        if len(self.am_labels):
            anims.append(self.am_labels[i].animate.set_opacity(0.35))
        return anims


def cracked_house(W=5.6, H=2.4):
    """thumbnail picture: the house with its left pillar crumbled and the roof tilting (no option named)."""
    h = House(W, H, labels=False)
    p = h.pillars[0]
    for d, (dx, dy, a) in zip(p.drums, [(-0.32, 0.12, 1.35), (0.3, 0.12, -1.45), (0.0, 0.36, 0.25)]):
        d.rotate(a).move_to([h.xs[0] + dx, h.base.get_top()[1] + dy, 0])
    p.flutes.set_opacity(0)
    p.cap.shift(DOWN * (H - 0.05)).rotate(0.4)
    h.roof.rotate(9 * DEGREES, about_point=h.roof.get_corner(DR))
    crack = VMobject(stroke_color=C_BAD, stroke_width=7).set_points_as_corners(
        [h.roof.get_center() + np.array(v) for v in ((-0.2, 0.75, 0), (0.05, 0.4, 0), (-0.15, 0.15, 0), (0.1, -0.2, 0))])
    for t in h.trees[:1]:
        t[1].set_fill(C_DEAD)
    return VGroup(h, crack)


def hand_ring(r=1.0, s=0.7, colored=False, stroke=None):
    """8 stakeholders in a circle, holding hands (the circle line), a tree + a drop of water in the middle."""
    kinds = [k for k, _, _ in ROLES] * 2
    ppl = VGroup(*[stakeholder(k, s, stroke=stroke).move_to(r * np.array([np.cos(a), np.sin(a), 0]))
                   for k, a in zip(kinds, PI / 2 - np.arange(8) * TAU / 8)])
    if colored:
        ring = VGroup(*[Arc(radius=r, start_angle=PI / 2 - q * PI / 2, angle=-PI / 2, color=PILLARS[q][2],
                            stroke_width=8) for q in range(4)])
    else:
        ring = Circle(radius=r, color=WHITE, stroke_width=7)
    mid = VGroup(tree(0.75 * r), Circle(radius=0.12 * r, fill_color=C_WATER, fill_opacity=1, stroke_width=0)
                 ).arrange(RIGHT, buff=0.06, aligned_edge=DOWN).move_to(ORIGIN)
    return VGroup(ring, ppl, mid)


def few_rule(s=1.0, stroke=None):
    """two crowned people on a podium above a dimmed crowd (C: an influential minority dominates)."""
    pod = RoundedRectangle(corner_radius=0.06, width=1.0, height=0.35, fill_color="#475569", fill_opacity=1,
                           stroke_width=0)
    kings = VGroup(person(C_GOLD, 0.95, crown=True, stroke=stroke), person(C_GOLD, 0.95, crown=True, stroke=stroke)
                   ).arrange(RIGHT, buff=0.12).next_to(pod, UP, buff=0.02)
    crowd = VGroup(*[person(C_CROWD, 0.7, stroke=stroke).set_opacity(0.45) for _ in range(6)]
                   ).arrange(RIGHT, buff=0.06).next_to(pod, DOWN, buff=0.15)
    return VGroup(pod, kings, crowd).scale(s)


def fewer_people(s=1.0, stroke=None):
    """a crowd where most people fade out, with a down arrow (B: participation minimised)."""
    ppl = VGroup(*[person(C_CROWD, 0.8, stroke=stroke) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.12)
    for k in (0, 2, 3, 5, 6, 7):
        ppl[k].set_opacity(0.18)
    arr = Arrow(UP * 0.5, DOWN * 0.5, color=C_PART, buff=0, stroke_width=10).next_to(ppl, RIGHT, buff=0.2)
    return VGroup(ppl, arr).scale(s)


def banned_eia(s=1.0, color=C_TRANS, ban_color=C_BAD):
    cb = clipboard(color)
    b = ban(1.05, ban_color, 14).move_to(cb)
    return VGroup(cb, b).scale(s)


def opt_icon(letter, s=1.0):
    """neutral A–D icons: A hand ring · B fading crowd · C crowned few · D banned EIA sheet (none highlighted)."""
    if letter == "A":
        g = hand_ring(0.9, 0.62)
    elif letter == "B":
        g = fewer_people(1.0)
    elif letter == "C":
        g = few_rule(1.0)
    else:
        g = banned_eia(0.6)
    return g.move_to(ORIGIN).scale(s)


def option_tiles(side=1.7):
    tiles = VGroup()
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = opt_icon(L, 1)
        ic.scale_to_fit_width(side * 0.66)
        if ic.height > side * 0.66:
            ic.scale_to_fit_height(side * 0.66)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


# ---------------------------------------------------------------- variant A: why did the roof cave in?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#065F46", "#14B8A6")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ጣሪያው", 118)
        h2 = amb("ለምን ፈረሰ?", 118, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0)
        head.to_edge(LEFT, buff=0.55).set_y(top - 0.45 - head.height / 2)
        sub = bold("GOOD GOVERNANCE?", 46, WHITE, stroke=9).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        if sub.width > 6.0:
            sub.scale_to_fit_width(6.0)
        pic = cracked_house(4.6, 2.2)
        pic.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        pic.align_to(UP * (top - 0.35), UP)
        self.add(pic, head, sub, band)


# ---------------------------------------------------------------- variant B: ban or join hands?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("መከልከል", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 56, YEL)
        right = amb("መተባበር?", 96, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45)
        row.scale_to_fit_width(min(row.width, 11.6)).set_x(-0.2)
        row.set_y(top - 0.45 - row.height / 2)
        g1 = banned_eia(0.95, color=WHITE, ban_color=WHITE).next_to(row, DOWN, buff=0.35).set_x(left.get_x())
        g2 = hand_ring(1.15, 0.85, stroke=3).next_to(row, DOWN, buff=0.35).set_x(right.get_x())
        q = bold("?", 200, YEL, stroke=14).move_to((g1.get_center() + g2.get_center()) / 2)
        self.add(g1, g2, glow(q, YEL, w=30), q, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ማን", 120)
        h2 = amb("ይወስን?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("GOOD GOVERNANCE?", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#065F46", "#14B8A6")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ጣሪያው", 110)
        h2 = amb("ለምን ፈረሰ?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        pic = cracked_house(4.6, 2.2).scale_to_fit_width(5.6).next_to(head, DOWN, buff=0.45).set_x(-0.3)
        topic = bold("GOOD GOVERNANCE?", 60, WHITE, stroke=8).scale_to_fit_width(5.6).next_to(pic, DOWN, buff=0.4
                                                                                             ).set_x(-0.3)
        self.add(pic, head, topic, band)
