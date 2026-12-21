#!/usr/bin/env python3
"""Batch 7 probe 2: which head world axis swings during Idle_No_Loop.

The head bone direction barely moves during the shake segment (it stays
bowed), so a bone-direction read cannot confirm a head shake. A "no"
shake is a twist about the head's long axis: the facing direction must
swing side to side while the bone direction holds. This prints the head
pose-bone world matrix applied to all three local axes at shake frames
vs the static tail, for Idle_No_Loop and the Idle_Rail_Loop control.
Local staging only."""
import bpy, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
infile, action_name = argv[0], argv[1]
frames = [int(x) for x in argv[2].split(",")]

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=infile)
arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
arm = max(arms, key=lambda o: len(o.pose.bones))
bpy.context.view_layer.objects.active = arm
acts = [a for a in bpy.data.actions if a.name in (action_name, action_name + "_root")]
if not acts:
    raise SystemExit(f"action not found: {action_name}")
if not arm.animation_data:
    arm.animation_data_create()
arm.animation_data.action = acts[0]
head = arm.pose.bones["mixamorig:Head"]
for f in frames:
    bpy.context.scene.frame_set(f)
    bpy.context.view_layer.update()
    mw = arm.matrix_world @ head.matrix
    rot = mw.to_3x3()
    axes = {ax: tuple(round(v, 3) for v in (rot @ Vector(vv))) for ax, vv in
            [("X", (1, 0, 0)), ("Y", (0, 1, 0)), ("Z", (0, 0, 1))]}
    print(f"FRAME {f} " + " ".join(f"{k}={v}" for k, v in axes.items()))
print("DONE")
