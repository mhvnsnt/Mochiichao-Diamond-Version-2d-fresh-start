#!/usr/bin/env python3
"""Blender headless mid-frame stick-figure preview.
Usage: blender -b --python render_preview.py -- <infile> <outfile> <fraction> [action_name]
Builds spheres+cylinders from pose-bone world positions at the chosen
frame fraction, so bone-only files (BVH/glTF skeleton/FBX) still read
visually. No game integration."""
import bpy, sys, math, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
infile, outfile, frac = argv[0], argv[1], float(argv[2])
action_name = argv[3] if len(argv) > 3 else None

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
ext = os.path.splitext(infile)[1].lower()
if ext == ".bvh":
    bpy.ops.import_anim.bvh(filepath=infile, axis_forward='-Z', axis_up='Y', target='ARMATURE')
elif ext == ".gltf":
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
# action selection
if action_name:
    cands = [action_name, action_name + "_Rig", action_name + "_rig"]
    acts = [a for a in bpy.data.actions if a.name in cands]
    print("ACTION_MATCH:", [a.name for a in acts], "ALL:", [a.name for a in bpy.data.actions][:60])
    if acts:
        if not arm.animation_data:
            arm.animation_data_create()
        arm.animation_data.action = acts[0]
        print("ACTION_FRANGE:", tuple(acts[0].frame_range))
    else:
        raise SystemExit(f"action not found: {action_name}")
# frame range
f_start, f_end = bpy.context.scene.frame_start, bpy.context.scene.frame_end
if arm.animation_data and arm.animation_data.action:
    fr = arm.animation_data.action.frame_range
    f_start, f_end = int(fr[0]), int(fr[1])
frame = int(f_start + (f_end - f_start) * frac)
bpy.context.scene.frame_set(frame)
bpy.context.view_layer.update()
print(f"FRAME {frame} range {f_start}-{f_end}")

def cyl_between(p1, p2, r, mat):
    d = p2 - p1
    L = d.length
    if L < 1e-6:
        return None
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L, vertices=8,
        location=(p1 + p2) / 2)
    o = bpy.context.active_object
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    o.data.materials.append(mat)
    return o

mat = bpy.data.materials.new("stick")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.2, 0.6, 0.9, 1.0)
mat_head = bpy.data.materials.new("head")
mat_head.use_nodes = True
mat_head.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.95, 0.75, 0.2, 1.0)

pts = {}
for b in arm.pose.bones:
    hw = arm.matrix_world @ b.head
    tw = arm.matrix_world @ b.tail
    pts[b.name] = (hw, tw)
    # joint sphere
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
# ground grid plane
bpy.ops.mesh.primitive_plane_add(size=size * 2.5, location=(center.x, center.y, mn.z - 0.01))
pl = bpy.context.active_object
pm = bpy.data.materials.new("ground")
pm.use_nodes = True
pm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.15, 0.15, 0.15, 1.0)
pl.data.materials.append(pm)
# camera: front-side 3/4 view
cam_loc = center + Vector((size * 0.9, -size * 1.4, size * 0.7))
bpy.ops.object.camera_add(location=cam_loc)
cam = bpy.context.active_object
bpy.context.scene.camera = cam
# track to center
empty = bpy.data.objects.new("Target", None)
bpy.context.collection.objects.link(empty)
empty.location = center
con = cam.constraints.new('TRACK_TO')
con.target = empty
con.track_axis = 'TRACK_NEGATIVE_Z'
con.up_axis = 'UP_Y'
# light
bpy.ops.object.light_add(type='SUN', location=cam_loc + Vector((0, 0, size)))
sun = bpy.context.active_object
sun.data.energy = 3.0
bpy.context.scene.render.engine = 'BLENDER_WORKBENCH'
bpy.context.scene.display.shading.type = 'SOLID'
bpy.context.scene.display.shading.color_type = 'MATERIAL'
bpy.context.scene.render.resolution_x = 640
bpy.context.scene.render.resolution_y = 640
bpy.context.scene.render.filepath = outfile
bpy.context.scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print("WROTE", outfile)
