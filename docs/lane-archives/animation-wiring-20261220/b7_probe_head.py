#!/usr/bin/env python3
"""Batch 7 probe: head-bone world direction across Idle_No_Loop frames.

Batch 4 left Idle_No_Loop unwired because stills alone show no shake beat
and asked for a motion-proof (head-yaw track). This script supplies that
proof from Blender itself: import the staged UAL2 GLB, set the
Idle_No_Loop action, and print the Head pose-bone world head/tail and
direction vector at shake-extreme frames vs a static-tail frame and vs
the Idle_Rail_Loop control. No game integration; local staging only."""
import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
infile = argv[0]
action_name = argv[1] if len(argv) > 1 else "Idle_No_Loop"
frames = [int(x) for x in argv[2].split(",")] if len(argv) > 2 else [0, 10, 14, 20, 30, 45]

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
bpy.ops.import_scene.gltf(filepath=infile)
arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
arm = max(arms, key=lambda o: len(o.pose.bones))
bpy.context.view_layer.objects.active = arm
acts = [a for a in bpy.data.actions if a.name in (action_name, action_name + "_Rig", action_name + "_rig", action_name + "_root")]
print("ACTION_MATCH:", [a.name for a in acts])
if not acts:
    raise SystemExit(f"action not found: {action_name}")
if not arm.animation_data:
    arm.animation_data_create()
arm.animation_data.action = acts[0]
print("ACTION_FRANGE:", tuple(acts[0].frame_range))
head = arm.pose.bones.get("mixamorig:Head") or arm.pose.bones.get("Head")
neck = arm.pose.bones.get("mixamorig:Neck") or arm.pose.bones.get("Neck")
print("HEAD_BONE:", head.name if head else None, "NECK_BONE:", neck.name if neck else None)
base_dir = None
for f in frames:
    bpy.context.scene.frame_set(f)
    bpy.context.view_layer.update()
    hw = arm.matrix_world @ head.head
    tw = arm.matrix_world @ head.tail
    d = tw - hw
    if base_dir is None:
        base_dir = d.copy()
    ang = math.degrees(base_dir.angle(d)) if d.length > 1e-9 and base_dir.length > 1e-9 else 0.0
    print(f"FRAME {f} head_head=({hw.x:.3f},{hw.y:.3f},{hw.z:.3f}) "
          f"head_tail=({tw.x:.3f},{tw.y:.3f},{tw.z:.3f}) "
          f"dir=({d.x:.3f},{d.y:.3f},{d.z:.3f}) angle_vs_frame0={ang:.2f}deg "
          f"head_rot_quat={tuple(round(v, 4) for v in head.rotation_quaternion)}")
print("DONE")
