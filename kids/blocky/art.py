"""Channel art for Chombe Kids: the profile picture (800x800) and the banner (2560x1440).

Renders our own characters in the meadow world of Option C, then art_text.py adds the Amharic name.
  ART=logo   python3 art.py -- frames 12 out --res 800x800 --samples 64
  ART=banner python3 art.py -- frames 12 out --res 2560x1440 --samples 64
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa
from mathutils import Vector  # noqa

import avatar as A  # noqa
import blocks as B  # noqa
import engine as E  # noqa
import scene_c as S  # noqa
import world as W  # noqa
from engine import Shot, Track  # noqa

ART = os.environ.get('ART', 'logo')


def build():
    film = E.Film('ጮምቤ ልጆች', 1.0)
    film.river = False
    w = S.build()
    w.build_mesh()
    S.decorate(w)
    W.block_clouds(12, (-90, 90, 40, 140), 28, seed=9)
    B.sky_world(sun_elev=34, sun_rot=150)
    film.setup_camera()
    ch, bu = A.build_chombe(), A.build_bubu()
    flat = lambda x, y, t: 1.0  # noqa
    tc, tb = Track(ch, flat, 1), Track(bu, flat, 2)
    film.tracks += [tc, tb]
    if ART == 'logo':
        tc.at(0, -0.62, 4.0, -12)
        tb.at(0, 0.62, 4.0, 12)
        tc.act(-2, 3, 'wave', side='R')
        tb.act(-2, 3, 'wave', side='L')
        for tr in (tc, tb):
            tr.act(0, 1, 'smile', v=1.0)
            tr.act(-2, 3, 'look', target=(0, 0.4, 2.4))
        film.shots = [Shot('logo', 0, 1.1, [(0, (0.0, 0.5, 1.75), (0.0, 4.0, 2.4), 36), (1, (0.0, 0.5, 1.75), (0.0, 4.0, 2.4), 36)],
                           fstop=2.8, focus=(0, 3.7, 2.4))]
    else:
        lion, mouse, gm = A.build_lion(1.3), A.build_mouse(0.42), A.build_grandma()
        tl, tm, tg = Track(lion, flat, 3), Track(mouse, flat, 4), Track(gm, flat, 5)
        film.tracks += [tl, tm, tg]
        tc.at(0, 1.4, 6.0, 12)
        tb.at(0, 6.6, 6.0, -12)
        tc.act(-2, 3, 'wave', side='L')
        tb.act(-2, 3, 'wave', side='R')
        tg.at(0, -1.0, 6.8, 18)
        tg.act(-2, 3, 'wave', side='L')
        tl.at(0, 9.0, 7.0, -20)
        tl.act(-2, 3, 'smile', v=1.0)
        tm.at(0, 9.0, 7.0, -20)
        tm.act(-2, 3, 'wave', side='R')
        for tr in (tc, tb, tg, tm):
            tr.act(-2, 3, 'smile', v=1.0)
        head = lion.piv['head']

        def ride(t):
            mouse.root.location = head.matrix_world @ Vector((0.0, 0.06, 1.06))
            mouse.root.rotation_euler = (0, 0, lion.root.rotation_euler[2])
        film.hooks.append(ride)
        film.shots = [Shot('banner', 0, 1.1, [(0, (4.0, -3.6, 2.4), (4.0, 6.0, 2.05), 28), (1, (4.0, -3.6, 2.4), (4.0, 6.0, 2.05), 28)],
                           fstop=99)]
    film.music = []
    film.narr = []
    film.cards = []
    return film


if __name__ == '__main__':
    E.main(build)
