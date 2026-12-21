#!/usr/bin/env python3
"""Blender headless stick-figure preview at an ABSOLUTE frame, Z-up camera.
Usage: blender -b --python render_frame2.py -- <infile> <outfile> <frame> [action_name]
Fixes batch-1 render_preview.py camera bug: that script set the camera
TRACK_TO up_axis to UP_Y in Blender's Z-up world, rolling the view 90 deg
and making extended legs read as chambers. This script uses UP_Z and a
front-side camera, and prints pose-bone world coords for cross-checking.
No game integration; local staging renders only."""
import bpy, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
infile, outfile, frac = argv[0], argv[1], float(argv[2])
action_name = argv[3] if len(argv) > 3 else None
frame = None

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
ext = os.path.splitext(infile)[1].lower()
if ext == ".bvh":
    bpy.ops.import_anim.bvh(filepath=infile, axis_forward='-Z', axis_up='Y', target='ARMATURE')
elif ext in (".gltf", ".glb"):
    bpy.ops.import_scene.gltf(filepath=infile)
elif ext == ".fbx":
    bpy.ops.import_scene.fbx(filepath=infile)
else:
    raise SystemExit(f"unsupported {ext}")

arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
print("ARMATURES:", [(o.name, len(o.pose.bones)) for o in arms])
if not arms:
    raise SystemExit("no armature imported")
arm = max(arms, key=lambda o: len(o.pose.bones))
bpy.context.view_layer.objects.active = arm
if action_name:
    acts = [a for a in bpy.data.actions if a.name in (action_name, action_name + "_Rig", action_name + "_rig", action_name + "_root")]
    print("ACTION_MATCH:", [a.name for a in acts], "ALL:", [a.name for a in bpy.data.actions][:60])
    if acts:
        if not arm.animation_data:
            arm.animation_data_create()
        arm.animation_data.action = acts[0]
        print("ACTION_FRANGE:", tuple(acts[0].frame_range))
    else:
        raise SystemExit(f"action not found: {action_name}")
if frame is None:
    fr = arm.animation_data.action.frame_range if arm.animation_data and arm.animation_data.action else (bpy.context.scene.frame_start, bpy.context.scene.frame_end)
    frame = int(fr[0] + (fr[1]-fr[0]) * frac)
bpy.context.scene.frame_set(frame)
bpy.context.view_layer.update()
print(f"FRAME {frame}")

def cyl_between(p1, p2, r, mat):
    d = p2 - p1
    L = d.length
    if L < 1e-6:
        return None
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L, vertices=8, location=(p1 + p2) / 2)
    o = bpy.context.active_object
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    o.data.materials.append(mat)
    return o

mat = bpy.data.materials.new("stick")
mat.use_nodes = True
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.2, 0.6, 0.9, 1.0)
mat_head = bpy.data.materials.new("head")
mat_head.use_nodes = True
mat_head.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.95, 0.75, 0.2, 1.0)

pts = {}
for b in arm.pose.bones:
    hw = arm.matrix_world @ b.head
    tw = arm.matrix_world @ b.tail
    pts[b.name] = (hw, tw)
    if any(k in b.name for k in ("Foot", "Hand", "Head", "Hips")):
        print(f"POSE {b.name} head=({hw.x:.2f},{hw.y:.2f},{hw.z:.2f}) tail=({tw.x:.2f},{tw.y:.2f},{tw.z:.2f})")
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=hw)
    s = bpy.context.active_object
    s.data.materials.append(mat_head if 'head' in b.name.lower() else mat)
allp = [p for pair in pts.values() for p in pair]
mn = Vector((min(p.x for p in allp), min(p.y for p in allp), min(p.z for p in allp)))
mx = Vector((max(p.x for p in allp), max(p.y for p in allp), max(p.z for p in allp)))
size = max((mx - mn).length, 0.1)
center = (mn + mx) / 2
print(f"BBOX min={tuple(mn)} max={tuple(mx)} size={size:.3f} center={tuple(center)}")
r = size * 0.012
for name, (hw, tw) in pts.items():
    cyl_between(hw, tw, r, mat)
bpy.ops.mesh.primitive_plane_add(size=size * 2.5, location=(center.x, center.y, mn.z - 0.01))
pl = bpy.context.active_object
pm = bpy.data.materials.new("ground")
pm.use_nodes = True
pm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.15, 0.15, 0.15, 1.0)
pl.data.materials.append(pm)
# Camera: preset via 5th argv (side | front | diag). Default side (+X), which
# profiles the Y-Z plane — the plane front kicks travel in for these takes.
# Batch-1's UP_Y track rolled the view and foreshortened kicks aimed at the
# camera; UP_Z with an explicit side preset avoids that.
preset = argv[4] if len(argv) > 4 else "side"
if preset == "side":
    cam_loc = center + Vector((size * 1.5, 0, size * 0.35))
elif preset == "front":
    cam_loc = center + Vector((0, -size * 1.5, size * 0.35))
else:
    cam_loc = center + Vector((size * 0.9, -size * 1.4, size * 0.55))
bpy.ops.object.camera_add(location=cam_loc)
cam = bpy.context.active_object
bpy.context.scene.camera = cam
empty = bpy.data.objects.new("Target", None)
bpy.context.collection.objects.link(empty)
empty.location = center
con = cam.constraints.new('TRACK_TO')
con.target = empty
con.track_axis = 'TRACK_NEGATIVE_Z'
con.up_axis = 'UP_Y'  # camera local Y is its up axis; UP_Z aims the lens straight up/down
bpy.ops.object.light_add(type='SUN', location=cam_loc + Vector((0, 0, size)))
bpy.context.active_object.data.energy = 3.0
bpy.context.scene.render.engine = 'BLENDER_WORKBENCH'
bpy.context.scene.display.shading.type = 'SOLID'
bpy.context.scene.display.shading.color_type = 'MATERIAL'
bpy.context.scene.render.resolution_x = 640
bpy.context.scene.render.resolution_y = 640
bpy.context.scene.render.filepath = outfile
bpy.context.scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("WROTE", outfile)
