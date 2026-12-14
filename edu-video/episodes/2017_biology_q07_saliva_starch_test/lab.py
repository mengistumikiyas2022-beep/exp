"""Drawings for 2017 Biology Q7 (saliva + starch test), shared by scenes.py and thumbnails.py.

Pure Manim shapes, no config changes. One colour per idea everywhere (pictures, chips, subtitles):
    starch / sugar → yellow · salivary amylase → teal · protein (meat, fish) → pink · fat → amber
    iodine → brown · blue-black (starch present) → indigo · Benedict's → blue · NaOH + copper sulphate (Biuret) → violet
"""
import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, TAU, UP, AnnularSector, Arc, Circle, Dot, Ellipse, Line, Polygon,
                   Rectangle, RegularPolygon, RoundedRectangle, VGroup, VMobject)

C_SUG = "#FDE047"     # starch, maltose, sugar
C_AMY = "#2DD4BF"     # salivary amylase
C_PROT = "#F472B6"    # protein
C_FAT = "#F59E0B"     # fat
C_IOD = "#D97706"     # iodine (yellow-brown)
C_BB = "#818CF8"      # "blue-black" as a text / label colour (the liquid itself is darker)
LIQ_BB = "#2E2A7A"    # blue-black liquid
LIQ_IOD = "#C77A1E"   # iodine-brown liquid (starch gone)
LIQ_PALE = "#E7D9B0"  # pale potato suspension
C_BEN = "#3B82F6"     # Benedict's solution (blue)
C_BRICK = "#C2410C"   # brick-red (reducing sugar)
C_BIU = "#A78BFA"     # Biuret (NaOH + copper sulphate) → protein
C_NAOH = "#CBD5E1"    # sodium hydroxide (colourless; light grey on screen)
C_CUSO = "#38BDF8"    # copper sulphate (sky blue)
C_SAL = "#A5F3FC"     # saliva drops
EDGE = "#0E1116"


def _smooth(pts, fill, stroke, sw=3, op=1.0):
    m = VMobject(fill_color=fill, fill_opacity=op, stroke_color=stroke, stroke_width=sw)
    m.set_points_smoothly([np.array([x, y, 0]) for x, y in pts] + [np.array([pts[0][0], pts[0][1], 0])])
    return m


# ------------------------------------------------------------------ molecules / enzyme
def chomper(r=0.22, col=C_AMY, mouth=60):
    """an enzyme 'chomper': an open mouth that bites at whatever it touches."""
    a = mouth * PI / 180
    body = AnnularSector(inner_radius=0, outer_radius=r, angle=2 * PI - a, start_angle=a / 2,
                         fill_color=col, fill_opacity=1, stroke_color=EDGE, stroke_width=2)
    eye = Dot([r * 0.1, r * 0.5, 0], radius=r * 0.13, color=EDGE)
    return VGroup(body, eye)


def hexa(r=0.14, col=C_SUG):
    return RegularPolygon(6, fill_color=col, fill_opacity=1, stroke_color="#713F12", stroke_width=2).scale(r)


def hex_chain(n=6, r=0.14, col=C_SUG, gap=0.05):
    """starch: a chain of glucose rings. [0] = bonds, [1] = rings."""
    rings = VGroup(*[hexa(r, col) for _ in range(n)]).arrange(RIGHT, buff=gap)
    bonds = VGroup(*[Line(rings[i].get_right(), rings[i + 1].get_left(), stroke_color="#FEF9C3", stroke_width=3)
                     for i in range(n - 1)])
    return VGroup(bonds, rings)


def bead_chain(n=6, r=0.13, cols=(C_PROT, "#DB2777"), gap=0.06):
    """protein: amino-acid beads joined by bonds. [0] = bonds, [1] = beads."""
    beads = VGroup(*[Circle(radius=r, fill_color=cols[i % len(cols)], fill_opacity=1, stroke_color=EDGE,
                            stroke_width=2) for i in range(n)]).arrange(RIGHT, buff=gap)
    bonds = VGroup(*[Line(beads[i].get_right(), beads[i + 1].get_left(), stroke_color="#FBCFE8", stroke_width=4)
                     for i in range(n - 1)])
    return VGroup(bonds, beads)


def fat_drop(r=0.4, col=C_FAT):
    d = Circle(radius=r, fill_color=col, fill_opacity=0.95, stroke_color="#B45309", stroke_width=3)
    sh = Ellipse(width=r * 0.6, height=r * 0.35, fill_color="#FEF3C7", fill_opacity=0.7, stroke_width=0
                 ).move_to([-r * 0.35, r * 0.35, 0])
    return VGroup(d, sh)


def no_sign(m, color="#EF4444", w=6):
    r = max(m.width, m.height) / 2 + 0.1
    c = Circle(radius=r, stroke_color=color, stroke_width=w).move_to(m)
    sl = Line(c.get_center() + r * np.array([-0.7, 0.7, 0]), c.get_center() + r * np.array([0.7, -0.7, 0]),
              stroke_color=color, stroke_width=w)
    return VGroup(c, sl)


def tear(r=0.1, col=C_SAL):
    """a teardrop (tip up)."""
    ts = np.linspace(0, TAU, 40, endpoint=False)
    pts = [(r * np.sin(t) * np.sin(t / 2) * 1.1, r * np.cos(t)) for t in ts]
    return _smooth(pts, col, EDGE, sw=1.5)


# ------------------------------------------------------------------ foods
def potato(s=1.0):
    body = _smooth([(-0.5, 0.05), (-0.35, 0.3), (0.05, 0.36), (0.42, 0.26), (0.55, 0.0), (0.4, -0.27), (0.0, -0.33),
                    (-0.38, -0.26)], "#B7814A", "#5C3A1A", sw=3)
    eyes = VGroup(*[Dot([x, y, 0], radius=0.035, color="#6B4423") for x, y in ((-0.22, 0.1), (0.12, 0.17),
                                                                               (0.28, -0.1), (-0.05, -0.15))])
    return VGroup(body, eyes).scale(s)


def bread(s=1.0):
    loaf = _smooth([(-0.55, -0.28), (0.0, -0.3), (0.55, -0.28), (0.6, 0.02), (0.45, 0.3), (0.0, 0.38),
                    (-0.45, 0.3), (-0.6, 0.02)], "#D69E4E", "#7C4A12", sw=3)
    cuts = VGroup(*[Line([x - 0.08, 0.05, 0], [x + 0.08, 0.27, 0], stroke_color="#92400E", stroke_width=4)
                    for x in (-0.3, 0.0, 0.3)])
    return VGroup(loaf, cuts).scale(s)


def meat(s=1.0):
    steak = _smooth([(-0.55, 0.0), (-0.4, 0.28), (0.05, 0.33), (0.5, 0.22), (0.58, -0.05), (0.35, -0.3),
                     (-0.1, -0.32), (-0.45, -0.22)], "#B91C1C", "#7F1D1D", sw=3)
    fat = Arc(radius=0.42, start_angle=0.35, angle=1.9, stroke_color="#FECACA", stroke_width=5).move_to([0.0, 0.12, 0])
    bone = Circle(radius=0.09, fill_color="#FEF2F2", fill_opacity=1, stroke_color="#7F1D1D", stroke_width=2
                  ).move_to([0.15, -0.08, 0])
    return VGroup(steak, fat, bone).scale(s)


def fish(s=1.0):
    body = Ellipse(width=0.95, height=0.46, fill_color="#7DD3FC", fill_opacity=1, stroke_color="#0C4A6E", stroke_width=3)
    tail = Polygon([-0.42, 0, 0], [-0.68, 0.22, 0], [-0.68, -0.22, 0], fill_color="#38BDF8", fill_opacity=1,
                   stroke_color="#0C4A6E", stroke_width=3)
    eye = Dot([0.27, 0.06, 0], radius=0.045, color=EDGE)
    gill = Arc(radius=0.16, start_angle=PI / 2 + 0.4, angle=PI - 0.8, stroke_color="#0C4A6E", stroke_width=3
               ).move_to([0.14, 0.0, 0])
    return VGroup(tail, body, eye, gill).scale(s)


def mouth(s=1.0):
    """an open mouth: lips, teeth, tongue. .inner = the dark inside (for saliva drops)."""
    lips = Ellipse(width=1.7, height=1.05, fill_color="#FB7185", fill_opacity=1, stroke_color="#9F1239", stroke_width=4)
    inner = Ellipse(width=1.3, height=0.66, fill_color="#4C0519", fill_opacity=1, stroke_width=0)
    tongue = Ellipse(width=0.8, height=0.3, fill_color="#F43F5E", fill_opacity=1, stroke_width=0).move_to([0, -0.18, 0])
    teeth = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.16, height=0.13, fill_color=WHITE_, fill_opacity=1,
                                      stroke_width=0) for _ in range(5)]).arrange(RIGHT, buff=0.03).move_to([0, 0.24, 0])
    g = VGroup(lips, inner, tongue, teeth).scale(s)
    g.inner = inner
    return g


WHITE_ = "#F8FAFC"


# ------------------------------------------------------------------ glassware
def dropper(col=C_IOD, s=1.0):
    """a dropper filled with `col`; .tip = its lower end."""
    bulb = Ellipse(width=0.36, height=0.46, fill_color="#475569", fill_opacity=1, stroke_color="#E2E8F0",
                   stroke_width=2).move_to([0, 0.62, 0])
    glass = Rectangle(width=0.16, height=0.8, stroke_color="#E2E8F0", stroke_width=2, fill_opacity=0).move_to([0, 0.0, 0])
    liq = Rectangle(width=0.12, height=0.45, fill_color=col, fill_opacity=0.95, stroke_width=0).move_to([0, -0.15, 0])
    tip = Polygon([-0.08, -0.4, 0], [0.08, -0.4, 0], [0.0, -0.58, 0], fill_color=col, fill_opacity=0.95,
                  stroke_color="#E2E8F0", stroke_width=2)
    g = VGroup(liq, glass, bulb, tip).scale(s)
    return g


def dropper_tip(d):
    return d[3].get_bottom()


def bottle(col, s=1.0):
    body = RoundedRectangle(corner_radius=0.12, width=0.8, height=0.95, stroke_color="#E2E8F0", stroke_width=3,
                            fill_color=col, fill_opacity=0.85)
    shine = RoundedRectangle(corner_radius=0.04, width=0.1, height=0.55, fill_color=WHITE_, fill_opacity=0.35,
                             stroke_width=0).move_to(body.get_left() + RIGHT * 0.17)
    neck = Rectangle(width=0.3, height=0.2, stroke_color="#E2E8F0", stroke_width=3, fill_color=col, fill_opacity=0.6
                     ).next_to(body, UP, buff=0)
    cap = RoundedRectangle(corner_radius=0.04, width=0.4, height=0.16, fill_color="#334155", fill_opacity=1,
                           stroke_width=0).next_to(neck, UP, buff=0)
    return VGroup(body, shine, neck, cap).scale(s)


class TestTube(VGroup):
    """a test tube; .liquid is the fill (change it with .animate.set_fill), .surface_y the liquid level."""

    def __init__(self, w=0.9, h=3.0, level=0.55, col=LIQ_PALE, op=0.9):
        super().__init__()
        r = w / 2
        top = h - r
        arc = [np.array([r * np.cos(a), r * np.sin(a), 0]) for a in np.linspace(PI, 2 * PI, 24)]
        glass = VMobject(stroke_color="#E2E8F0", stroke_width=4)
        glass.set_points_as_corners([np.array([-r, top, 0])] + arc + [np.array([r, top, 0])])
        rim = Line([-r - 0.08, top, 0], [r + 0.08, top, 0], stroke_color="#E2E8F0", stroke_width=5)
        lvl = -r + level * h
        ri = r - 0.06
        arc_i = [np.array([ri * np.cos(a), ri * np.sin(a), 0]) for a in np.linspace(PI, 2 * PI, 24)]
        liq = VMobject(fill_color=col, fill_opacity=op, stroke_width=0)
        liq.set_points_as_corners([np.array([-ri, lvl, 0])] + arc_i + [np.array([ri, lvl, 0]), np.array([-ri, lvl, 0])])
        shine = Line([-r + 0.14, top - 0.25, 0], [-r + 0.14, 0.0, 0], stroke_color=WHITE_, stroke_width=4,
                     stroke_opacity=0.3)
        self.add(liq, glass, rim, shine)
        self.liquid = liq
        self._lvl = lvl
        self._r = r

    @property
    def surface(self):
        return np.array([self.liquid.get_center()[0], self.liquid.get_top()[1], 0])

    def inside(self, fx, fy):
        """a point inside the liquid: fx ∈ [-1, 1] across, fy ∈ [0, 1] from bottom to surface."""
        lq = self.liquid
        x = lq.get_center()[0] + fx * (lq.width / 2 - 0.12)
        y = lq.get_bottom()[1] + 0.15 + fy * (lq.height - 0.3)
        return np.array([x, y, 0])


def timer_face(r=0.55, col=C_AMY):
    ring = Circle(radius=r, stroke_color="#475569", stroke_width=6)
    knob = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.14, fill_color="#475569", fill_opacity=1,
                            stroke_width=0).next_to(ring, UP, buff=0.02)
    return VGroup(ring, knob)


def swatch(col, w=0.55, h=0.32):
    return RoundedRectangle(corner_radius=0.08, width=w, height=h, fill_color=col, fill_opacity=1,
                            stroke_color="#E2E8F0", stroke_width=2)
