"""Drawings for 2017 Biology Q5 (balanced diet: vegetables, beans, banana and orange), shared by scenes.py and
thumbnails.py.

Pure Manim shapes, no config changes. One colour per nutrient idea everywhere (bars, particles, subtitles, chips):
    carbohydrate → yellow · lipid (fat / oil) → amber · protein → pink · minerals & vitamins → green
The foods themselves are drawn in their natural colours.
"""
import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, Circle, Dot, Ellipse, Line, Polygon, RoundedRectangle, VGroup,
                   VMobject)

C_CARB = "#FDE047"   # carbohydrate (sugar, starch)
C_LIP = "#F59E0B"    # lipid (fat, oil)
C_PRO = "#F472B6"    # protein
C_MIN = "#4ADE80"    # minerals & vitamins
PLATE = "#1F2937"
RIM = "#CBD5E1"

NUTRIENTS = [  # option order: A, B, C, D
    ("A", "Carbohydrate", "ካርቦሃይድሬት", C_CARB),
    ("B", "Lipid", "ስብና ዘይት", C_LIP),
    ("C", "Protein", "ፕሮቲን", C_PRO),
    ("D", "Minerals · vitamins", "ማዕድን", C_MIN),
]


def _shape(pts, fill, stroke, sw=3):
    m = VMobject(fill_color=fill, fill_opacity=1, stroke_color=stroke, stroke_width=sw)
    m.set_points_smoothly([np.array([x, y, 0]) for x, y in pts] + [np.array([pts[0][0], pts[0][1], 0])])
    return m


def banana(s=1.0):
    """a curved banana (smile), brown tips."""
    out, inn = [], []
    for t in np.linspace(-1.15, 1.15, 13):
        out.append((0.95 * np.sin(t) * s, (-0.8 * np.cos(t) + 0.45) * s))
        inn.append((0.8 * np.sin(t) * s, (-0.5 * np.cos(t) + 0.45 + 0.1 * (1 - abs(t) / 1.15)) * s))
    pts = out + inn[::-1]
    body = _shape(pts, "#FACC15", "#A16207", 3 * s)
    tip1 = Dot([pts[0][0], pts[0][1] + 0.05 * s, 0], radius=0.06 * s, color="#5B3A12")
    tip2 = Dot([pts[12][0], pts[12][1] + 0.05 * s, 0], radius=0.06 * s, color="#5B3A12")
    ridge = VMobject(stroke_color="#EAB308", stroke_width=2 * s)
    ridge.set_points_smoothly([np.array([0.88 * np.sin(t) * s, (-0.68 * np.cos(t) + 0.47) * s, 0])
                               for t in np.linspace(-0.9, 0.9, 9)])
    return VGroup(body, ridge, tip1, tip2)


def orange_fruit(r=0.5):
    body = Circle(radius=r, fill_color="#FB923C", fill_opacity=1, stroke_color="#C2410C", stroke_width=3)
    shine = Ellipse(width=r * 0.5, height=r * 0.28, fill_color="#FED7AA", fill_opacity=0.7, stroke_width=0
                    ).rotate(0.6).move_to([-r * 0.35, r * 0.38, 0])
    pores = VGroup(*[Dot([r * 0.55 * np.cos(a), r * 0.5 * np.sin(a) - r * 0.1, 0], radius=0.018 * r / 0.5,
                         color="#EA580C") for a in np.linspace(0.3, 5.9, 7)])
    leaf = Ellipse(width=r * 0.62, height=r * 0.26, fill_color="#16A34A", fill_opacity=1, stroke_width=0
                   ).rotate(0.5).move_to([r * 0.32, r * 1.0, 0])
    stem = Dot([0, r * 0.95, 0], radius=0.05 * r / 0.5, color="#5B3A12")
    return VGroup(body, shine, pores, leaf, stem)


def bean(s=1.0, angle=0.0):
    """one kidney-shaped faba bean."""
    pts = []
    for t in np.linspace(0, 2 * PI, 18, endpoint=False):
        x, y = 0.26 * np.cos(t), 0.17 * np.sin(t)
        if y > 0:
            y -= 0.07 * np.exp(-(x / 0.1) ** 2)    # the kidney dent on top
        pts.append((x * s, y * s))
    b = _shape(pts, "#B7791F", "#78350F", 2.5 * s)
    hil = Line([-0.05 * s, 0.07 * s, 0], [0.05 * s, 0.07 * s, 0], stroke_color="#3F2A10", stroke_width=4 * s)
    hi = Ellipse(width=0.16 * s, height=0.05 * s, fill_color="#FCD9A0", fill_opacity=0.55, stroke_width=0
                 ).move_to([-0.08 * s, -0.04 * s, 0])
    return VGroup(b, hil, hi).rotate(angle)


def beans(s=1.0):
    spots = [(-0.3, 0.05, 0.3), (0.05, 0.15, -0.4), (0.35, 0.0, 0.9), (-0.12, -0.22, 1.6), (0.22, -0.28, -1.1),
             (-0.42, -0.25, 2.4), (0.0, 0.42, 0.2)]
    return VGroup(*[bean(s, a).move_to([x * s, y * s, 0]) for x, y, a in spots])


def leaf(s=1.0, angle=0.0, col="#22C55E"):
    """a leafy green (gomen / kale leaf) with a midrib and veins."""
    pts = [(0.0, -0.55), (0.28, -0.3), (0.36, 0.05), (0.24, 0.38), (0.0, 0.6), (-0.24, 0.38), (-0.36, 0.05),
           (-0.28, -0.3)]
    lf = _shape([(x * s, y * s) for x, y in pts], col, "#14532D", 2.5 * s)
    rib = Line([0, -0.7 * s, 0], [0, 0.5 * s, 0], stroke_color="#BBF7D0", stroke_width=3 * s)
    veins = VGroup(*[Line([0, y * s, 0], [d * 0.22 * s, (y + 0.15) * s, 0], stroke_color="#BBF7D0",
                          stroke_width=2 * s) for y in (-0.25, 0.0, 0.25) for d in (-1, 1)])
    return VGroup(lf, rib, veins).rotate(angle)


def tomato(r=0.3):
    body = Circle(radius=r, fill_color="#EF4444", fill_opacity=1, stroke_color="#991B1B", stroke_width=2.5)
    star = VGroup(*[Ellipse(width=r * 0.55, height=r * 0.16, fill_color="#16A34A", fill_opacity=1, stroke_width=0
                            ).rotate(a).move_to([np.cos(a) * r * 0.22, r * 0.7 + np.sin(a) * r * 0.1, 0])
                    for a in np.linspace(0, PI, 4)])
    shine = Ellipse(width=r * 0.4, height=r * 0.22, fill_color="#FECACA", fill_opacity=0.6, stroke_width=0
                    ).rotate(0.5).move_to([-r * 0.38, r * 0.25, 0])
    return VGroup(body, shine, star)


def vegetables(s=1.0):
    g = VGroup(leaf(0.95 * s, 0.5), leaf(0.85 * s, -0.4, "#16A34A").shift(RIGHT * 0.35 * s + DOWN * 0.05 * s),
               tomato(0.27 * s).shift(RIGHT * 0.1 * s + DOWN * 0.42 * s))
    return g


def plate(r=2.0):
    rim = Circle(radius=r, fill_color=PLATE, fill_opacity=1, stroke_color=RIM, stroke_width=5)
    inner = Circle(radius=r * 0.78, stroke_color=RIM, stroke_width=2, stroke_opacity=0.35)
    return VGroup(rim, inner)


def drumstick(s=1.0):
    """a chicken drumstick (meat icon)."""
    meat = _shape([(-0.5, 0.25), (-0.15, 0.45), (0.2, 0.3), (0.32, 0.0), (0.1, -0.25), (-0.3, -0.25), (-0.55, -0.05)],
                  "#B45309", "#78350F", 3)
    bone = VGroup(Line([0.25, -0.1, 0], [0.7, -0.45, 0], stroke_color="#F5F5F4", stroke_width=12),
                  Dot([0.72, -0.4, 0], radius=0.09, color="#F5F5F4"), Dot([0.66, -0.52, 0], radius=0.09, color="#F5F5F4"))
    shine = Ellipse(width=0.3, height=0.12, fill_color="#FDBA74", fill_opacity=0.6, stroke_width=0
                    ).rotate(0.4).move_to([-0.2, 0.25, 0])
    return VGroup(bone, meat, shine).scale(s)


def no_sign(m, color="#EF4444", w=7):
    """a red 'none' circle with a slash over mobject m."""
    r = max(m.width, m.height) / 2 + 0.12
    c = Circle(radius=r, stroke_color=color, stroke_width=w).move_to(m)
    sl = Line(c.get_center() + r * np.array([-0.7, 0.7, 0]), c.get_center() + r * np.array([0.7, -0.7, 0]),
              stroke_color=color, stroke_width=w)
    return VGroup(c, sl)


def oil_bottle(s=1.0):
    body = RoundedRectangle(corner_radius=0.16, width=0.62, height=1.0, fill_color="#FBBF24", fill_opacity=0.85,
                            stroke_color="#E5E7EB", stroke_width=3)
    neck = RoundedRectangle(corner_radius=0.05, width=0.26, height=0.3, fill_color="#FBBF24", fill_opacity=0.85,
                            stroke_color="#E5E7EB", stroke_width=3).next_to(body, UP, buff=-0.02)
    cap = RoundedRectangle(corner_radius=0.04, width=0.3, height=0.12, fill_color="#DC2626", fill_opacity=1,
                           stroke_width=0).next_to(neck, UP, buff=0)
    lab = RoundedRectangle(corner_radius=0.05, width=0.5, height=0.36, fill_color="#FEF3C7", fill_opacity=1,
                           stroke_width=0).move_to(body).shift(DOWN * 0.08)
    drop = oil_drop(0.12).move_to(lab)
    return VGroup(body, neck, cap, lab, drop).scale(s)


def oil_drop(r=0.3, col=C_LIP):
    pts = []
    for t in np.linspace(-PI / 2, 3 * PI / 2, 20, endpoint=False):
        x, y = r * np.cos(t), r * np.sin(t)
        if y > 0:
            x *= 1 - y / (1.9 * r)
            y *= 1.7
        pts.append((x, y))
    d = _shape(pts, col, "#B45309", 2.5)
    sh = Ellipse(width=r * 0.35, height=r * 0.6, fill_color="#FEF3C7", fill_opacity=0.65, stroke_width=0
                 ).move_to([-r * 0.35, r * 0.1, 0])
    return VGroup(d, sh)


def avocado(s=1.0):
    pts = [(0.0, -0.62), (0.4, -0.45), (0.48, -0.05), (0.3, 0.38), (0.0, 0.58), (-0.3, 0.38), (-0.48, -0.05),
           (-0.4, -0.45)]
    skin = _shape(pts, "#14532D", "#052E16", 3)
    flesh = _shape([(x * 0.84, y * 0.86 - 0.02) for x, y in pts], "#BEF264", "#84CC16", 2)
    pit = Circle(radius=0.2, fill_color="#92400E", fill_opacity=1, stroke_color="#451A03", stroke_width=2
                 ).move_to([0, -0.17, 0])
    return VGroup(skin, flesh, pit).scale(s)


def spoon(s=1.0):
    bowl = Ellipse(width=0.62, height=0.38, fill_color="#94A3B8", fill_opacity=1, stroke_color="#E2E8F0",
                   stroke_width=3)
    oil = Ellipse(width=0.48, height=0.24, fill_color=C_LIP, fill_opacity=1, stroke_width=0).move_to(bowl)
    handle = Line(bowl.get_right() + LEFT * 0.02, bowl.get_right() + RIGHT * 0.85 + UP * 0.25,
                  stroke_color="#E2E8F0", stroke_width=9)
    return VGroup(handle, bowl, oil).scale(s)


def battery(s=1.0, level=1.0, col=C_LIP):
    shell = RoundedRectangle(corner_radius=0.08, width=0.95, height=0.5, stroke_color="#E2E8F0", stroke_width=4)
    nub = RoundedRectangle(corner_radius=0.03, width=0.08, height=0.22, fill_color="#E2E8F0", fill_opacity=1,
                           stroke_width=0).next_to(shell, RIGHT, buff=0)
    w = max(0.01, 0.83 * level)
    fill = RoundedRectangle(corner_radius=0.04, width=w, height=0.38, fill_color=col, fill_opacity=1, stroke_width=0)
    fill.move_to(shell.get_left() + RIGHT * (0.06 + w / 2))
    return VGroup(shell, nub, fill).scale(s)


def bilayer(n=7, s=1.0, col=C_LIP):
    """a patch of the cell membrane: two rows of phospholipids (round heads, two lipid tails each)."""
    g = VGroup()
    dx = 0.3
    for i in range(n):
        x = (i - (n - 1) / 2) * dx
        for sg in (1, -1):
            head = Circle(radius=0.1, fill_color="#93C5FD", fill_opacity=1, stroke_width=0).move_to([x, sg * 0.42, 0])
            tails = VGroup(*[Line([x + d, sg * 0.32, 0], [x + d, sg * 0.05, 0], stroke_color=col, stroke_width=4)
                             for d in (-0.045, 0.045)])
            g.add(VGroup(tails, head))
    return g.scale(s)


def scatter_in_circle(center, r, n, seed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        a, rr = rng.uniform(0, 2 * PI), r * np.sqrt(rng.uniform(0.0, 1.0))
        out.append(np.array(center) + rr * np.array([np.cos(a), np.sin(a), 0]))
    return out


def butter(s=1.0):
    blk = RoundedRectangle(corner_radius=0.06, width=0.8, height=0.42, fill_color="#FDE68A", fill_opacity=1,
                           stroke_color="#CA8A04", stroke_width=3)
    top = Polygon([-0.4, 0.21, 0], [-0.25, 0.36, 0], [0.55, 0.36, 0], [0.4, 0.21, 0], fill_color="#FEF3C7",
                  fill_opacity=1, stroke_color="#CA8A04", stroke_width=3)
    return VGroup(blk, top).scale(s)


def peanut(s=1.0, angle=0.0):
    a = Ellipse(width=0.36, height=0.3, fill_color="#D6A46A", fill_opacity=1, stroke_width=0).shift(LEFT * 0.14)
    b = Ellipse(width=0.36, height=0.3, fill_color="#D6A46A", fill_opacity=1, stroke_width=0).shift(RIGHT * 0.14)
    w = Ellipse(width=0.2, height=0.2, fill_color="#D6A46A", fill_opacity=1, stroke_width=0)
    out = VGroup(a.copy().set_fill(opacity=0).set_stroke("#92400E", 3), b.copy().set_fill(opacity=0).set_stroke("#92400E", 3))
    return VGroup(out, a, b, w).rotate(angle).scale(s)


def nuts(s=1.0):
    return VGroup(peanut(s, 0.3).shift(LEFT * 0.22 * s), peanut(s, -0.5).shift(RIGHT * 0.2 * s + DOWN * 0.12 * s),
                  peanut(s, 1.2).shift(UP * 0.22 * s))
