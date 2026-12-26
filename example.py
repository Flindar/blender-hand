# A hand holding a wooden handle. Saves hand.blend next to this file.
#   blender -b -P example.py
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from hand import *

start(); materials()
mat('wood', (.17, .080, .036), .62, grain='wood', bump=.4); mat('iron', (.30, .31, .34), .35, metal=1, grain='metal')
grip = empty('Grip'); grip.rotation_euler = (math.radians(18), math.radians(-28), math.radians(62))
tube('Handle', 'wood', grip, [(0, 0, -.22), (0, 0, -.08), (0, 0, .08), (0, 0, .34)], (.024, .022, .022, .025), 24, 8, .04)
lathe('Pommel', 'iron', grip, [(.020, -.25), (.032, -.24), (.031, -.21), (.024, -.20)], seg=28, cap=True)
hand(grip, side=-1)
path = os.path.join(HERE, 'hand.blend'); bpy.ops.wm.save_as_mainfile(filepath=path); print('SAVED', path)