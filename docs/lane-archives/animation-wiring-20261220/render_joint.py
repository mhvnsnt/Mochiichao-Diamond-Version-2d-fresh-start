#!/usr/bin/env python3
"""Blender headless JOINT-to-joint preview (FBX skeletons only).
Usage: blender -b --python render_joint.py -- <fbx> <outfile> <frame>
Why: the community FBX skeletons store hip/abdomen/neck/buttock bones with
use_connect=False and rest offsets that do not meet (144_05: hip tail
z=98.26 vs abdomen head z=105.49 in rest pose). A head->tail stick render
therefore draws a torso/leg gap even though the joint POSITIONS form a
coherent pose. This renderer draws parent-head -> child-head segments, so
it shows the pose the joints actually make; leaf bones draw head->tail.
It does NOT fix the file — it only visualizes joint positions. Any clip
wired from this renderer is labeled verification=verified-joint-render,
never verified-direct-preview, and the rest-gap cause stays in the notes.
No game integration; local staging renders only."""
import bpy, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
infile, outfile, frame = argv[0], argv[1], int(argv[2])
preset = argv[3] if len(argv) > 3 else "diag"

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
bpy.ops.import_scene.fbx(filepath=infile)
arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
arm = max(arms, key=lambda o: len(o.pose.bones))
bpy.context.view_layer.objects.active = arm
if arm.animation_data and arm.animation_data.action:
    print("ACTION_FRANGE:", tuple(arm.animation_data.action.frame_range))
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

heads = {}
for b in arm.pose.bones:
    hw = arm.matrix_world @ b.head
    tw = arm.matrix_world @ b.tail
    heads[b.name] = (hw, tw)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.2, location=hw)
    s = bpy.context.active_object
    s.data.materials.append(mat_head if 'head' in b.name.lower() else mat)
allp = [p for pair in heads.values() for p in pair]
mn = Vector((min(p.x for p in allp), min(p.y for p in allp), min(p.z for p in allp)))
mx = Vector((max(p.x for p in allp), max(p.y for p in allp), max(p.z for p in allp)))
size = max((mx - mn).length, 0.1)
center = (mn + mx) / 2
print(f"BBOX size={size:.3f} center={tuple(center)}")
r = size * 0.012
for b in arm.pose.bones:
    hw, tw = heads[b.name]
    if b.children:
        for c in b.children:
            cyl_between(hw, heads[c.name][0], r, mat)
    else:
        cyl_between(hw, tw, r, mat)
bpy.ops.mesh.primitive_plane_add(size=size * 2.5, location=(center.x, center.y, mn.z - 0.01))
pl = bpy.context.active_object
pm = bpy.data.materials.new("ground")
pm.use_nodes = True
pm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.15, 0.15, 0.15, 1.0)
pl.data.materials.append(pm)
if preset == "side":
    cam_loc = center + Vector((size * 1.5, 0, size * 0.35))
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
con.up_axis = 'UP_Y'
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
