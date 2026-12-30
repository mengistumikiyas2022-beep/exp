import math
import sys
import time
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa
from mathutils import Vector  # noqa

import blocks as B  # noqa
import world as W  # noqa
import avatar as A  # noqa
import scene_a as S  # noqa

B.reset()
t0 = time.time()
w = S.build()
w.build_mesh()
S.decorate(w)
W.block_clouds(10, (-60, 60, 20, 80), 26, seed=2)
B.sky_world(sun_elev=40, sun_rot=35)
ch = A.build_chombe()
bu = A.build_bubu()
ay = A.build_grandma()
zc = w.top(-1.5, 3)
ch.place(-1.6, 4, zc, 10)
bu.place(0.6, 4.3, w.top(0.6, 4.3), -20)
ay.place(2, 19.5, w.top(2, 19.5), 180)
A.pose(ch, 0, arms={'L': (0, 0, 10), 'R': (-150, 0, -10)}, look=(0.3, 0.2), mouth=0.5, smile=1)
A.pose(bu, 0, look=(-0.4, 0), brows=-0.6, mouth=0.2)
A.pose(ay, 0, arms={'L': (-140, 0, 20), 'R': (0, 0, -6)}, mouth=0.3)
print('build', time.time() - t0)
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam'))
bpy.context.scene.collection.objects.link(cam)
bpy.context.scene.camera = cam
which = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'a'
if which == 'a':
    cam.location = (3.8, -2.5, 2.6)
    tgt = Vector((-0.4, 4.2, 1.6))
    cam.data.lens = 32
else:
    cam.location = (-14, -12, 10)
    tgt = Vector((0, 12, 0))
    cam.data.lens = 24
cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.dof.use_dof = which == 'a'
cam.data.dof.focus_distance = (tgt - cam.location).length
cam.data.dof.aperture_fstop = 4.0
B.render_setup((960, 540), 16)
bpy.context.scene.render.filepath = f'/tmp/blk/test_{which}.png'
t1 = time.time()
bpy.ops.render.render(write_still=True)
print('render', time.time() - t1)
