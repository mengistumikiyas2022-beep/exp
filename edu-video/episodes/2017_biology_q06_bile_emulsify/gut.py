"""Drawings for 2017 Biology Q6 (small intestine: bile emulsifies fats for lipase), shared by scenes.py and
thumbnails.py.

Pure Manim shapes, no config changes. One colour per idea everywhere (pictures, chips, subtitles):
    fat / lipid → amber · bile → green · lipase → teal · protein / amino acids → pink · starch / glucose → yellow
    acid (HCl) → orange · water → blue · blood capillary → red · lacteal (lymph) → cream
Organs on the gut map are drawn in muted natural colours so the idea colours stay readable on top of them.
"""
import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, AnnularSector, Circle, Dot, Ellipse, Line, Polygon, RegularPolygon,
                   RoundedRectangle, VGroup, VMobject)

C_FAT = "#F59E0B"     # fat / lipid (same amber as Biology Q5)
C_BILE = "#84CC16"    # bile (green-yellow)
C_LIPASE = "#2DD4BF"  # lipase (teal)
C_PROT = "#F472B6"    # protein, amino acids, proteases
C_SUG = "#FDE047"     # starch, glucose
C_ACID = "#FB923C"    # hydrochloric acid
C_WATER = "#60A5FA"   # water
C_BLOOD = "#F43F5E"   # blood capillary
C_LACT = "#FEF3C7"    # lacteal (lymph)

ORG_STOM = "#F9A8D4"
ORG_SI = "#FDA4AF"
ORG_LI = "#C08457"
ORG_LIVER = "#9A3412"
ORG_GB = "#4D7C0F"
ORG_PANC = "#FCD9A8"


def _shape(pts, fill, stroke, sw=3, op=1.0):
    m = VMobject(fill_color=fill, fill_opacity=op, stroke_color=stroke, stroke_width=sw)
    m.set_points_smoothly([np.array([x, y, 0]) for x, y in pts] + [np.array([pts[0][0], pts[0][1], 0])])
    return m


def _path(pts):
    m = VMobject()
    m.set_points_smoothly([np.array([x, y, 0]) for x, y in pts])
    return m


def tube(pts, col, w, edge="#0E1116"):
    """a gut tube: dark outline under a coloured core."""
    core = _path(pts).set_stroke(col, w)
    rim = _path(pts).set_stroke(edge, w + 5, opacity=0.9)
    return VGroup(rim, core)


# ------------------------------------------------------------------ gut map
STOMACH = [(0.6, 2.15), (1.2, 2.35), (1.75, 2.0), (1.85, 1.3), (1.5, 0.75), (0.85, 0.6), (0.3, 0.72), (0.12, 0.98),
           (0.45, 1.12), (0.95, 1.2), (1.1, 1.6), (0.78, 1.95)]
SI_PATH = [(0.18, 0.88), (-0.3, 0.85), (-0.6, 0.45), (-0.45, 0.05), (0.05, -0.1), (0.45, -0.35), (0.9, -0.52),
           (1.2, -0.74), (0.9, -0.95), (0.0, -0.95), (-0.9, -0.95), (-1.2, -1.17), (-0.9, -1.4), (0.0, -1.4),
           (0.9, -1.4), (1.2, -1.62), (0.9, -1.85), (0.0, -1.85), (-0.9, -1.85), (-1.25, -2.1), (-1.62, -2.3)]
LI_PATH = [(-1.62, -2.45), (-1.88, -2.0), (-1.92, -1.0), (-1.85, -0.45), (-1.5, -0.25), (0.0, -0.28), (1.45, -0.27),
           (1.85, -0.45), (1.92, -1.2), (1.85, -2.0), (1.5, -2.45), (0.9, -2.62), (0.5, -2.75), (0.45, -3.05)]
LIVER = [(-2.25, 2.05), (-1.2, 2.45), (-0.1, 2.42), (0.3, 2.2), (0.1, 1.88), (-0.55, 1.5), (-1.4, 1.2), (-2.1, 1.25)]
PANC = [(-0.35, 0.45), (0.3, 0.52), (1.0, 0.5), (1.6, 0.62), (1.78, 0.47), (1.0, 0.27), (0.2, 0.2), (-0.35, 0.25)]


class GutMap(VGroup):
    """schematic digestive tract (front view: the body's right side, with the liver, is on screen left)."""

    def __init__(self, s=1.0):
        super().__init__()
        k = s
        sc = lambda pts: [(x * k, y * k) for x, y in pts]   # noqa: E731
        self.eso = tube(sc([(0.5, 3.1), (0.58, 2.6), (0.68, 2.12)]), ORG_STOM, 14 * k)
        self.liver = _shape(sc(LIVER), ORG_LIVER, "#451A03", 3 * k)
        self.gb = Ellipse(width=0.36 * k, height=0.58 * k, fill_color=ORG_GB, fill_opacity=1, stroke_color="#1A2E05",
                          stroke_width=3 * k).rotate(0.5).move_to([-0.95 * k, 1.12 * k, 0])
        self.duct = _path(sc([(-0.88, 0.86), (-0.74, 0.68), (-0.58, 0.52)])).set_stroke(C_BILE, 5 * k)
        self.si = tube(sc(SI_PATH), ORG_SI, 13 * k)
        self.pancreas = _shape(sc(PANC), ORG_PANC, "#9A3412", 2.5 * k)
        self.stomach = _shape(sc(STOMACH), ORG_STOM, "#9D174D", 3 * k)
        self.li = tube(sc(LI_PATH), ORG_LI, 19 * k)
        self.add(self.liver, self.si, self.li, self.pancreas, self.duct, self.gb, self.eso, self.stomach)
        self.k = k

    def at(self, name):
        """anchor point of a part (current position)."""
        k = self.k
        if name == "si":
            return self.si[1].point_from_proportion(0.62)
        if name == "duo":
            return self.si[1].point_from_proportion(0.07)
        if name == "li":
            return self.li[1].point_from_proportion(0.42)
        if name == "li_asc":
            return self.li[1].point_from_proportion(0.14)
        if name == "li_desc":
            return self.li[1].point_from_proportion(0.68)
        if name == "rectum":
            return self.li[1].get_end()
        part = {"stomach": self.stomach, "liver": self.liver, "gb": self.gb, "pancreas": self.pancreas,
                "eso": self.eso}[name]
        return part.get_center() + (np.array([0.0, 0.05 * k, 0]) if name == "stomach" else 0)


def kidney(s=1.0):
    pts = []
    for t in np.linspace(0, 2 * PI, 22, endpoint=False):
        x, y = 0.32 * np.cos(t), 0.46 * np.sin(t)
        if x > 0:
            x -= 0.14 * np.exp(-(y / 0.14) ** 2)   # the hilum dent
        pts.append((x, y))
    body = _shape(pts, "#B91C1C", "#450A0A", 3)
    ureter = _path([(0.12, -0.05), (0.3, -0.35), (0.32, -0.7)]).set_stroke("#FDE68A", 5)
    return VGroup(ureter, body).scale(s)


# ------------------------------------------------------------------ molecules / actors
def fat_drop(r=1.0, col=C_FAT, coat=None):
    """a round fat droplet (sphere look). coat: a colour for a thin bile coat on its surface."""
    body = Circle(radius=r, fill_color=col, fill_opacity=1, stroke_color=coat or "#B45309",
                  stroke_width=max(1.5, 4 * min(1.0, r)) if coat is None else max(2.0, 6 * min(1.0, r)))
    shine = Ellipse(width=r * 0.55, height=r * 0.32, fill_color="#FEF3C7", fill_opacity=0.55, stroke_width=0
                    ).rotate(0.6).move_to([-r * 0.38, r * 0.42, 0])
    return VGroup(body, shine)


def bile_salt(s=1.0, angle=0.0):
    """an emulsifier molecule: a green water-loving head and a fat-loving tail."""
    head = Circle(radius=0.09, fill_color=C_BILE, fill_opacity=1, stroke_width=0)
    tail = Line([0, -0.08, 0], [0, -0.34, 0], stroke_color=C_BILE, stroke_width=4)
    return VGroup(tail, head).scale(s).rotate(angle)


def bile_drop(r=0.3):
    pts = []
    for t in np.linspace(-PI / 2, 3 * PI / 2, 20, endpoint=False):
        x, y = r * np.cos(t), r * np.sin(t)
        if y > 0:
            x *= 1 - y / (1.9 * r)
            y *= 1.7
        pts.append((x, y))
    d = _shape(pts, C_BILE, "#365314", 2.5)
    sh = Ellipse(width=r * 0.35, height=r * 0.6, fill_color="#ECFCCB", fill_opacity=0.6, stroke_width=0
                 ).move_to([-r * 0.35, r * 0.1, 0])
    return VGroup(d, sh)


def chomper(r=0.22, col=C_LIPASE, mouth=60):
    """an enzyme 'chomper' (lipase / protease): an open mouth that bites at whatever it touches."""
    a = mouth * PI / 180
    body = AnnularSector(inner_radius=0, outer_radius=r, angle=2 * PI - a, start_angle=a / 2,
                         fill_color=col, fill_opacity=1, stroke_color="#0E1116", stroke_width=2)
    eye = Dot([r * 0.1, r * 0.5, 0], radius=r * 0.13, color="#0E1116")
    return VGroup(body, eye)


def flask(s=1.0, col=C_ACID):
    """a conical flask of acid."""
    glass = Polygon([-0.12, 0.45, 0], [0.12, 0.45, 0], [0.12, 0.15, 0], [0.42, -0.4, 0], [-0.42, -0.4, 0],
                    [-0.12, 0.15, 0], stroke_color="#E2E8F0", stroke_width=3, fill_opacity=0)
    liq = Polygon([-0.27, -0.12, 0], [0.27, -0.12, 0], [0.39, -0.37, 0], [-0.39, -0.37, 0], fill_color=col,
                  fill_opacity=0.9, stroke_width=0)
    return VGroup(liq, glass).scale(s)


def bead_chain(n=6, r=0.13, cols=(C_PROT, "#DB2777"), gap=0.06):
    """a chain of beads (protein = amino acids joined by bonds)."""
    beads = VGroup(*[Circle(radius=r, fill_color=cols[i % len(cols)], fill_opacity=1, stroke_color="#0E1116",
                            stroke_width=2) for i in range(n)]).arrange(RIGHT, buff=gap)
    bonds = VGroup(*[Line(beads[i].get_right(), beads[i + 1].get_left(), stroke_color="#FBCFE8", stroke_width=4)
                     for i in range(n - 1)])
    return VGroup(bonds, beads)


def hexa(r=0.14, col=C_SUG):
    return RegularPolygon(6, fill_color=col, fill_opacity=1, stroke_color="#713F12", stroke_width=2).scale(r)


def hex_chain(n=6, r=0.14, col=C_SUG, gap=0.05):
    """starch: a chain of glucose rings."""
    rings = VGroup(*[hexa(r, col) for _ in range(n)]).arrange(RIGHT, buff=gap)
    bonds = VGroup(*[Line(rings[i].get_right(), rings[i + 1].get_left(), stroke_color="#FEF9C3", stroke_width=3)
                     for i in range(n - 1)])
    return VGroup(bonds, rings)


def fatty_acid(s=1.0, col=C_FAT):
    """a fatty acid: a zig-zag carbon tail with a small head."""
    pts = [np.array([0.11 * i, 0.06 * (i % 2), 0]) for i in range(6)]
    z = VMobject(stroke_color=col, stroke_width=4).set_points_as_corners(pts)
    head = Dot(pts[0], radius=0.05, color="#FDE68A")
    return VGroup(z, head).scale(s)


def glycerol(s=1.0, col="#FDE68A"):
    """glycerol: a 3-carbon backbone (comb)."""
    spine = Line([0, 0.16, 0], [0, -0.16, 0], stroke_color=col, stroke_width=5)
    teeth = VGroup(*[Line([0, y, 0], [0.12, y, 0], stroke_color=col, stroke_width=4) for y in (0.14, 0, -0.14)])
    return VGroup(spine, teeth).scale(s)


def water_drop(r=0.12, col=C_WATER):
    pts = []
    for t in np.linspace(-PI / 2, 3 * PI / 2, 16, endpoint=False):
        x, y = r * np.cos(t), r * np.sin(t)
        if y > 0:
            x *= 1 - y / (1.9 * r)
            y *= 1.7
        pts.append((x, y))
    return _shape(pts, col, "#1E3A8A", 1.5)


def villus(h=4.2, w=1.9):
    """a villus in long section: epithelium finger, red capillary loop near the wall, cream lacteal in the middle.
    Returns VGroup(wall, capillary, lacteal) with .cap_path / .lact_path for flowing particles."""
    hw = w / 2

    def dome(rx, y0, y_top):
        """U shape: up the left side from y0, a half-ellipse dome reaching y_top, down the right side."""
        ry = min(rx, y_top - y0)
        pts = [np.array([-rx, y0, 0]), np.array([-rx, y_top - ry, 0])]
        pts += [np.array([-rx * np.cos(a), y_top - ry + ry * np.sin(a), 0]) for a in np.linspace(0.12, PI - 0.12, 15)]
        pts += [np.array([rx, y_top - ry, 0]), np.array([rx, y0, 0])]
        return pts
    wall = VMobject(fill_color="#3B1D2A", fill_opacity=1, stroke_color=ORG_SI, stroke_width=10)
    wall.set_points_as_corners(dome(hw, -h / 2, h / 2) + [np.array([-hw, -h / 2, 0])])
    ci = hw * 0.62
    capillary = VMobject().set_points_as_corners(dome(ci, -h / 2 + 0.1, h / 2 - hw * 0.32)).set_stroke(C_BLOOD, 9)
    rungs = VGroup(*[Line([-ci, y, 0], [ci, y, 0], stroke_color=C_BLOOD, stroke_width=3, stroke_opacity=0.65)
                     for y in np.linspace(-h / 2 + 0.6, h / 2 - hw * 1.1, 4)])
    lt = hw * 0.2
    lact = RoundedRectangle(corner_radius=lt, width=2 * lt, height=h - hw * 1.3 - 0.1, fill_color=C_LACT,
                            fill_opacity=1, stroke_color="#D6B36A", stroke_width=2)
    lact.move_to([0, -h / 2 + (h - hw * 1.3 - 0.1) / 2 + 0.05, 0])
    g = VGroup(wall, VGroup(rungs, capillary), lact)
    g.cap_path, g.lact_ref = capillary, lact
    return g


def scatter_hex(center, w, h, n, spacing, seed=0, jitter=0.12):
    """n points on a jittered hex grid inside a w×h box around center, nearest to the centre first."""
    for _ in range(40):   # shrink the grid until n points fit
        pts = _hex_pts(center, w, h, spacing, seed, jitter)
        if len(pts) >= n:
            break
        spacing *= 0.96
    pts.sort(key=lambda p: (p[0] - center[0]) ** 2 / (w * w) + (p[1] - center[1]) ** 2 / (h * h))
    return pts[:n]


def _hex_pts(center, w, h, spacing, seed, jitter):
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    dy = spacing * 0.87
    pts = []
    rows = int(h / dy) + 1
    cols = int(w / spacing) + 1
    for r_ in range(rows):
        for c_ in range(cols):
            x = -w / 2 + spacing / 2 + c_ * spacing + (spacing / 2 if r_ % 2 else 0)
            y = -h / 2 + dy / 2 + r_ * dy
            if abs(x) > w / 2 - spacing * 0.4 or abs(y) > h / 2 - dy * 0.4:
                continue
            j = rng.uniform(-jitter, jitter, 2) * spacing
            pts.append(np.array([cx + x + j[0], cy + y + j[1], 0]))
    return pts


def no_sign(m, color="#EF4444", w=6):
    """a red 'none' circle with a slash over mobject m."""
    r = max(m.width, m.height) / 2 + 0.1
    c = Circle(radius=r, stroke_color=color, stroke_width=w).move_to(m)
    sl = Line(c.get_center() + r * np.array([-0.7, 0.7, 0]), c.get_center() + r * np.array([0.7, -0.7, 0]),
              stroke_color=color, stroke_width=w)
    return VGroup(c, sl)
