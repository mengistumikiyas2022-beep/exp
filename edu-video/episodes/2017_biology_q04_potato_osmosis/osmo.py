"""Drawings for 2017 Biology Q4 (potato slice in hypertonic / hypotonic solution), shared by scenes.py and thumbnails.py.

Pure Manim shapes, no config changes. One colour per idea everywhere:
    hypertonic / flaccid / water leaving → orange · hypotonic / turgid → teal · water molecules → blue ·
    solute (salt) → yellow · cell wall → lime · membrane → white · vacuole → light blue · red blood cell → red
"""
import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, Arc, Circle, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle,
                   VGroup, VMobject)

C_HYP = "#FB923C"    # hypertonic · flaccid · water out
C_HPO = "#2DD4BF"    # hypotonic · turgid · water in
C_WAT = "#60A5FA"    # water molecules / arrows
C_SOL = "#FACC15"    # solute (salt) particles
C_WALL = "#A3E635"   # cell wall
C_MEM = "#E2E8F0"    # cell membrane
C_VAC = "#93C5FD"    # vacuole (cell sap)
C_CYTO = "#1E3A26"   # cytoplasm
C_NUC = "#8B5CF6"    # nucleus
C_RBC = "#DC2626"    # red blood cell
POT = "#F3E3B3"      # potato flesh
SKIN = "#A16207"     # potato skin
GLASS = "#CBD5E1"
TINT_HYP = "#3B2412"  # hypertonic liquid tint
TINT_HPO = "#0E3338"  # hypotonic liquid tint

_rng = np.random.default_rng(4)
SOL_IN = [(_rng.uniform(-0.36, 0.36), _rng.uniform(-0.34, 0.34)) for _ in range(5)]   # cell-sap solutes (rel.)


def plant_cell(center, w, h, s=0.0, k=1.0, sol=SOL_IN):
    """A plant cell drawn for state s: 0 = normal, -1 = plasmolysed (membrane pulled off the wall, small vacuole),
    +1 = turgid (vacuole swollen, membrane pressed on the wall, wall bulging a little). The cell-sap solutes keep
    their number, so they crowd together as the vacuole shrinks."""
    cx, cy = center[0], center[1]
    sp, sn = max(s, 0.0), max(-s, 0.0)
    ww, wh = w * (1 + 0.04 * sp), h * (1 + 0.04 * sp)
    wall = RoundedRectangle(corner_radius=0.1 * k, width=ww, height=wh, stroke_color=C_WALL, stroke_width=8 * k)
    in_w, in_h = ww - 0.12 * k, wh - 0.12 * k
    f = 0.9 + 0.1 * sp - 0.36 * sn
    fh = 0.88 + 0.12 * sp - 0.3 * sn
    pw, ph = in_w * f, in_h * fh
    mem = RoundedRectangle(corner_radius=min(pw, ph) * (0.18 + 0.3 * sn), width=pw, height=ph, fill_color=C_CYTO,
                           fill_opacity=0.95, stroke_color=C_MEM, stroke_width=3 * k)
    v = 0.68 + 0.14 * sp - 0.1 * sn
    vw, vh = pw * v, ph * v
    vx = cx + pw * 0.08
    vac = RoundedRectangle(corner_radius=min(vw, vh) * 0.35, width=vw, height=vh, fill_color=C_VAC, fill_opacity=0.42,
                           stroke_color=C_VAC, stroke_width=2.5 * k).move_to([vx, cy, 0])
    nr = 0.085 * k * (1 - 0.2 * sn)
    nx = max((cx - pw / 2 + vx - vw / 2) / 2, cx - pw / 2 + nr + 0.04 * k)
    nuc = Circle(radius=nr, fill_color=C_NUC, fill_opacity=1, stroke_width=0).move_to(
        [nx, cy + ph * 0.12, 0])
    dots = VGroup(*[Dot([vx + rx * vw, cy + ry * vh, 0], radius=0.032 * k, color=C_SOL) for rx, ry in sol])
    wall.move_to([cx, cy, 0])
    mem.move_to([cx, cy, 0])
    g = VGroup(mem, vac, nuc, dots, wall)
    g.wall, g.mem, g.vac = wall, mem, vac
    return g


def strip(x0, y0, length, beta, k=1.0):
    """A potato strip clamped at (x0, y0), `length` long, bent down by a total angle beta (0 = straight and firm,
    ~1.3 = limp). Uniform curvature, so its length stays the same while it droops."""
    n = 28
    pts = [np.array([x0, y0, 0.0])]
    ds = length / n
    for i in range(n):
        th = -beta * (i + 0.5) / n
        pts.append(pts[-1] + ds * np.array([np.cos(th), np.sin(th), 0.0]))
    outer = VMobject(stroke_color=SKIN, stroke_width=24 * k).set_points_smoothly(pts)
    inner = VMobject(stroke_color=POT, stroke_width=17 * k).set_points_smoothly(pts)
    return VGroup(outer, inner)


def clamp(x0, y0, k=1.0):
    blk = RoundedRectangle(corner_radius=0.05, width=0.3 * k, height=0.62 * k, fill_color="#475569", fill_opacity=1,
                           stroke_color="#94A3B8", stroke_width=2)
    screw = Line(UP * 0.42 * k, UP * 0.2 * k, stroke_color="#94A3B8", stroke_width=5)
    return VGroup(blk, screw).move_to([x0 - 0.08 * k, y0 + 0.08 * k, 0])


def slice_side(w=1.5, h=0.32):
    """a potato slice seen from the side (cream flesh, brown skin rim, a few speckles)."""
    body = RoundedRectangle(corner_radius=h * 0.45, width=w, height=h, fill_color=POT, fill_opacity=1,
                            stroke_color=SKIN, stroke_width=4)
    sp = VGroup(*[Dot([x, y, 0], radius=0.022, color="#D6B97A") for x, y in
                  ((-0.45 * w / 1.5, 0.04), (-0.1, -0.06), (0.3 * w / 1.5, 0.05), (0.5 * w / 1.5, -0.04))])
    return VGroup(body, sp)


def beaker(w=3.2, h=3.0, tint=TINT_HPO, level=0.78):
    """open glass beaker with liquid; .liq is the liquid rectangle."""
    liq = Rectangle(width=w - 0.12, height=h * level, fill_color=tint, fill_opacity=0.95, stroke_width=0)
    liq.move_to([0, -h / 2 + h * level / 2 + 0.06, 0])
    surf = Line([-w / 2 + 0.06, liq.get_top()[1], 0], [w / 2 - 0.06, liq.get_top()[1], 0], stroke_color="#94A3B8",
                stroke_width=2, stroke_opacity=0.6)
    glass = VMobject(stroke_color=GLASS, stroke_width=5).set_points_as_corners(
        [[-w / 2 - 0.15, h / 2, 0], [-w / 2, h / 2 - 0.12, 0], [-w / 2, -h / 2, 0], [w / 2, -h / 2, 0],
         [w / 2, h / 2 - 0.12, 0], [w / 2 + 0.15, h / 2, 0]])
    ticks = VGroup(*[Line([-w / 2 + 0.02, y, 0], [-w / 2 + 0.25, y, 0], stroke_color=GLASS, stroke_width=2,
                          stroke_opacity=0.6) for y in np.linspace(-h / 2 + 0.4, h / 2 - 0.5, 4)])
    g = VGroup(liq, surf, ticks, glass)
    g.liq = liq
    return g


def scatter(box_center, bw, bh, n, color, r, seed, avoid=None):
    """n dots spread over a box (optionally avoiding a (x0, x1, y0, y1) zone)."""
    rng = np.random.default_rng(seed)
    out = VGroup()
    tries = 0
    while len(out) < n and tries < 4000:
        tries += 1
        x = box_center[0] + rng.uniform(-bw / 2 + r * 2, bw / 2 - r * 2)
        y = box_center[1] + rng.uniform(-bh / 2 + r * 2, bh / 2 - r * 2)
        if avoid and avoid[0] < x < avoid[1] and avoid[2] < y < avoid[3]:
            continue
        if any(np.hypot(x - d.get_x(), y - d.get_y()) < 3.2 * r + 0.05 for d in out):
            continue
        out.add(Dot([x, y, 0], radius=r, color=color))
    return out


def rbc(center, r=0.7, g=0.0):
    """red blood cell seen from above; g = 0 normal biconcave disc (pale centre) → 1 swollen round."""
    R = r * (1 + 0.42 * g)
    body = Circle(radius=R, fill_color=C_RBC, fill_opacity=1, stroke_color="#FCA5A5", stroke_width=3)
    pale = Circle(radius=0.45 * R, fill_color="#F87171", fill_opacity=0.75 * (1 - g), stroke_width=0)
    shine = Arc(radius=0.62 * R, start_angle=PI * 0.6, angle=PI * 0.35, stroke_color="#FFFFFF", stroke_width=4,
                stroke_opacity=0.15 + 0.5 * g)
    return VGroup(body, pale, shine).move_to(center)


def hippo(s=1.0):
    head = Ellipse(width=1.25, height=0.95, fill_color="#A78BFA", fill_opacity=1, stroke_color="#4C1D95", stroke_width=3)
    snout = Ellipse(width=1.05, height=0.55, fill_color="#C4B5FD", fill_opacity=1, stroke_color="#4C1D95",
                    stroke_width=3).move_to(DOWN * 0.28)
    nos = VGroup(*[Ellipse(width=0.1, height=0.07, fill_color="#4C1D95", fill_opacity=1, stroke_width=0).move_to(
        [x, -0.2, 0]) for x in (-0.18, 0.18)])
    eyes = VGroup(*[VGroup(Circle(radius=0.1, fill_color="#FFFFFF", fill_opacity=1, stroke_width=0),
                           Dot(radius=0.045, color="#111827").shift(RIGHT * 0.02)).move_to([x, 0.24, 0])
                    for x in (-0.27, 0.27)])
    ears = VGroup(*[Circle(radius=0.11, fill_color="#8B5CF6", fill_opacity=1, stroke_color="#4C1D95",
                           stroke_width=3).move_to([x, 0.48, 0]) for x in (-0.45, 0.45)])
    return VGroup(ears, head, snout, nos, eyes).scale(s)


def water_mol(s=1.0):
    """tiny H₂O icon: blue O with two small white H."""
    o = Circle(radius=0.11, fill_color=C_WAT, fill_opacity=1, stroke_width=0)
    hs = VGroup(*[Circle(radius=0.055, fill_color="#F1F5F9", fill_opacity=1, stroke_width=0).move_to(
        [0.12 * np.cos(a), 0.12 * np.sin(a), 0]) for a in (-PI / 2 - 0.9, -PI / 2 + 0.9)])
    return VGroup(hs, o).scale(s)
