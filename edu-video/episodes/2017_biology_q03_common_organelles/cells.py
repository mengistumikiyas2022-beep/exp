"""Cell and organelle drawings for 2017 Biology Q3 (shared by scenes.py and thumbnails.py).

Pure Manim shapes, no config changes. Every organelle has one fixed colour everywhere (cells, Venn, chips):
    nucleus purple · mitochondria orange · ER cyan · Golgi blue · lysosome magenta · centriole grey
    chloroplast green · vacuole light blue (translucent) · cell wall lime
"""
import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, Arc, Circle, Dot, Ellipse, Line, ParametricFunction,
                   Polygon, Rectangle, RoundedRectangle, VGroup, VMobject)

COL = dict(nucleus="#8B5CF6", mito="#FB923C", er="#22D3EE", golgi="#60A5FA", lyso="#E879F9",
           centriole="#CBD5E1", chloro="#16A34A", vacuole="#93C5FD", wall="#A3E635", membrane="#E2E8F0")
C_AN = "#F472B6"     # animal-only idea -> pink
C_PL = "#A3E635"     # plant-only idea  -> lime
C_BOTH = "#FACC15"   # found in both    -> yellow


def nucleus(s=1.0):
    g = VGroup(Circle(radius=0.32, fill_color=COL["nucleus"], fill_opacity=0.95, stroke_color="#C4B5FD", stroke_width=3),
               Dot([0.08, 0.05, 0], radius=0.1, color="#DDD6FE"))
    return g.scale(s)


def mito(s=1.0):
    body = Ellipse(width=0.8, height=0.38, fill_color=COL["mito"], fill_opacity=1, stroke_color="#FED7AA", stroke_width=3)
    xs = np.linspace(-0.3, 0.3, 9)
    pts = [np.array([x, 0.1 if i % 2 else -0.1, 0]) for i, x in enumerate(xs)]
    cr = VMobject(stroke_color="#7C2D12", stroke_width=2.5).set_points_smoothly(pts)
    return VGroup(body, cr).scale(s)


def er(s=1.0):
    lines = VGroup(*[ParametricFunction(lambda t, k=k: np.array([t, 0.15 * k + 0.045 * np.sin(11 * t + k), 0]),
                                        t_range=[-0.38, 0.38], stroke_color=COL["er"], stroke_width=5)
                     for k in (-1, 0, 1)])
    ribo = VGroup(*[Dot([x, 0.15 + 0.045 * np.sin(11 * x + 1) + 0.07, 0], radius=0.025, color="#E0F2FE")
                    for x in np.linspace(-0.32, 0.32, 6)])
    return VGroup(lines, ribo).scale(s)


def golgi(s=1.0):
    arcs = VGroup(*[Arc(radius=0.5 - 0.02 * i, start_angle=PI / 2 - (0.55 - 0.08 * i), angle=2 * (0.55 - 0.08 * i),
                        stroke_color=COL["golgi"], stroke_width=6).shift(DOWN * 0.12 * i) for i in range(4)])
    arcs.move_to([0, 0, 0])
    ves = VGroup(*[Dot(p, radius=0.045, color=COL["golgi"]) for p in ([0.36, -0.12, 0], [-0.36, -0.14, 0], [0.3, 0.2, 0])])
    return VGroup(arcs, ves).scale(s)


def lyso(s=1.0):
    c = Circle(radius=0.17, fill_color=COL["lyso"], fill_opacity=0.95, stroke_color="#FBCFE8", stroke_width=2.5)
    d = VGroup(*[Dot(p, radius=0.03, color="#4A044E") for p in ([-0.06, 0.04, 0], [0.06, 0.06, 0], [0.0, -0.07, 0])])
    return VGroup(c, d).scale(s)


def centriole(s=1.0):
    a = RoundedRectangle(corner_radius=0.05, width=0.36, height=0.13, fill_color=COL["centriole"], fill_opacity=1,
                         stroke_width=0)
    b = a.copy().rotate(PI / 2).shift(RIGHT * 0.24 + DOWN * 0.04)
    stripes = VGroup(*[Line([x, -0.06, 0], [x, 0.06, 0], stroke_color="#475569", stroke_width=1.5)
                       for x in (-0.1, 0.0, 0.1)])
    return VGroup(a, stripes, b).move_to([0, 0, 0]).scale(s)


def chloro(s=1.0):
    body = Ellipse(width=0.75, height=0.4, fill_color=COL["chloro"], fill_opacity=1, stroke_color="#86EFAC", stroke_width=3)
    grana = VGroup(*[VGroup(*[Line([x - 0.05, y, 0], [x + 0.05, y, 0], stroke_color="#14532D", stroke_width=3)
                              for y in (-0.06, 0.0, 0.06)]) for x in (-0.2, 0.0, 0.2)])
    return VGroup(body, grana).scale(s)


def vacuole(w=0.8, h=0.6, s=1.0):
    v = RoundedRectangle(corner_radius=min(w, h) * 0.35, width=w, height=h, fill_color=COL["vacuole"], fill_opacity=0.32,
                         stroke_color=COL["vacuole"], stroke_width=3)
    shine = Arc(radius=min(w, h) * 0.3, start_angle=PI * 0.6, angle=PI * 0.35, stroke_color=WHITE_, stroke_width=3,
                stroke_opacity=0.6).move_to(v.get_corner(UP + LEFT) + RIGHT * min(w, h) * 0.3 + DOWN * min(w, h) * 0.22)
    return VGroup(v, shine).scale(s)


WHITE_ = "#FFFFFF"


def wall_icon(s=1.0):
    outer = RoundedRectangle(corner_radius=0.06, width=0.7, height=0.55, stroke_color=COL["wall"], stroke_width=9)
    inner = RoundedRectangle(corner_radius=0.08, width=0.5, height=0.36, stroke_color=COL["membrane"], stroke_width=2)
    return VGroup(outer, inner).scale(s)


def membrane_icon(s=1.0):
    a = Arc(radius=0.3, start_angle=PI * 0.15, angle=PI * 0.7, stroke_color=COL["membrane"], stroke_width=4)
    b = Arc(radius=0.22, start_angle=PI * 0.15, angle=PI * 0.7, stroke_color=COL["membrane"], stroke_width=4)
    return VGroup(a, b).move_to([0, 0, 0]).scale(s)


def cyto_icon(s=1.0):
    blob = Ellipse(width=0.6, height=0.4, fill_color="#334155", fill_opacity=1, stroke_color=COL["membrane"], stroke_width=2)
    dots = VGroup(*[Dot(p, radius=0.025, color="#94A3B8") for p in ([-0.15, 0.05, 0], [0.1, -0.08, 0], [0.12, 0.1, 0],
                                                                    [-0.05, -0.1, 0])])
    return VGroup(blob, dots).scale(s)


ICON = dict(nucleus=nucleus, mito=mito, er=er, golgi=golgi, lyso=lyso, centriole=centriole, chloro=chloro,
            vacuole=lambda s=1.0: vacuole(0.7, 0.52, s), wall=wall_icon, membrane=membrane_icon, cyto=cyto_icon)
NAME = dict(nucleus="nucleus", mito="mitochondria", er="endoplasmic reticulum", golgi="Golgi apparatus",
            lyso="lysosome", centriole="centriole", chloro="chloroplast", vacuole="large vacuole", wall="cell wall",
            membrane="cell membrane", cyto="cytoplasm")
SHORT = dict(NAME, er="ER (endoplasmic reticulum)", golgi="Golgi")


def animal_cell():
    """round, soft animal cell (≈3.4 × 3.1). Organelles in .parts."""
    th = np.linspace(0, 2 * np.pi, 80, endpoint=False)
    r = 1.62 + 0.07 * np.sin(3 * th + 0.4) + 0.05 * np.cos(5 * th)
    pts = [np.array([1.05 * ri * np.cos(t), 0.95 * ri * np.sin(t), 0]) for ri, t in zip(r, th)]
    body = VMobject(fill_color="#3A1C2E", fill_opacity=0.85, stroke_color=COL["membrane"], stroke_width=5)
    body.set_points_smoothly(pts + [pts[0]])
    nuc = nucleus(1.35).move_to([-0.25, 0.12, 0])
    e = er(1.05).move_to([-0.2, 0.95, 0])
    g = golgi(0.9).move_to([0.9, 0.15, 0])
    m1 = mito(0.85).rotate(0.35).move_to([0.55, -0.85, 0])
    m2 = mito(0.85).rotate(-0.5).move_to([-1.05, -0.6, 0])
    l1 = lyso(1.0).move_to([-1.15, 0.5, 0])
    l2 = lyso(0.9).move_to([-0.1, -1.15, 0])
    cen = centriole(0.9).move_to([1.05, 0.95, 0])
    cell = VGroup(body, e, nuc, g, m1, m2, l1, l2, cen)
    cell.parts = dict(membrane=body, cyto=body, nucleus=nuc, er=e, golgi=g, mito=m1, mito2=m2, lyso=l1, lyso2=l2,
                      centriole=cen)
    return cell


def plant_cell():
    """boxy plant cell (≈3.6 × 3.0): cell wall, big central vacuole, chloroplasts. Organelles in .parts."""
    wall = RoundedRectangle(corner_radius=0.14, width=3.6, height=3.0, stroke_color=COL["wall"], stroke_width=12)
    mem = RoundedRectangle(corner_radius=0.2, width=3.3, height=2.7, fill_color="#16261A", fill_opacity=0.85,
                           stroke_color=COL["membrane"], stroke_width=3)
    vac = vacuole(1.95, 1.6).move_to([0.35, -0.05, 0])
    nuc = nucleus(1.0).move_to([-1.15, 0.75, 0])
    e = er(0.85).move_to([-1.15, 0.05, 0])
    g = golgi(0.75).move_to([-1.15, -0.72, 0])
    c1 = chloro(0.85).move_to([0.05, 1.07, 0])
    c2 = chloro(0.85).move_to([-0.1, -1.1, 0])
    c3 = chloro(0.85).move_to([0.9, -1.1, 0])
    c4 = chloro(0.85).rotate(PI / 2).move_to([1.47, 0.25, 0])
    m = mito(0.75).move_to([0.95, 1.07, 0])
    cell = VGroup(mem, vac, nuc, e, g, c1, c2, c3, c4, m, wall)
    cell.parts = dict(membrane=mem, cyto=mem, wall=wall, vacuole=vac, nucleus=nuc, er=e, golgi=g, chloro=c1,
                      chloro2=c2, chloro3=c3, chloro4=c4, mito=m)
    return cell
