"""Render proof frames from retargeted GLBs.
Usage: blender -b --python render_proofs.py -- <render_list.json> [only-substr]
- Imports each GLB, sets frame = round(proof_time * 24) (importer places
  animation keys at time*scene_fps; scene fps forced to 24 before import).
- Human GLBs carry proxy meshes. Creature skeleton GLBs get joint spheres +
  segment boxes added as children of the imported joint objects (same action).
- Camera auto-frames on the posed bounding box; front = glTF +Z -> Blender -Y.
- Ground plane at Blender Z=0 for floor-contact judging. EEVEE, 512x512.
"""
import bpy, json, sys, os, math
from mathutils import Vector, Quaternion

argv = sys.argv[sys.argv.index('--')+1:]
rl_path = argv[0]
start = int(argv[1]) if len(argv) > 1 and argv[1].isdigit() else 0
end = int(argv[2]) if len(argv) > 2 and argv[2].isdigit() else None
only = argv[3] if len(argv) > 3 else (argv[1] if len(argv) > 1 and not argv[1].isdigit() else None)
entries = json.load(open(rl_path))
if end is not None: entries = entries[start:end]
elif start: entries = entries[start:]
if only:
    entries = [e for e in entries if only in e['glb'] or only in e['clip_id']]
# resumable: skip entries whose PNGs all already exist
entries = [e for e in entries if not all(os.path.exists(e['png_base'] + f"-{c}.png") for c in e['cameras'])]
print(f"RENDER {len(entries)} entries", flush=True)

def clear():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for coll in (bpy.data.actions, bpy.data.meshes, bpy.data.armatures, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
        for x in list(coll):
            try: coll.remove(x)
            except Exception: pass

def look_at(obj, target):
    d = (target - obj.location).normalized()
    rot = d.to_track_quat('-Z', 'Y')
    obj.rotation_mode = 'QUATERNION'
    obj.rotation_quaternion = rot

def mat_for(name, color):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    if bsdf: bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    return m

for e in entries:
    clear()
    scene = bpy.context.scene
    # WORKBENCH, not EEVEE: prior batches proved WORKBENCH renders on this
    # CPU-only VM; EEVEE_NEXT shader-compiles for minutes/here (hung pilot).
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.type = 'SOLID'
    scene.display.shading.color_type = 'MATERIAL'
    scene.render.fps = 24
    scene.render.resolution_x = 512; scene.render.resolution_y = 512
    scene.world = bpy.data.worlds.new('W')
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get('Background')
    if bg: bg.inputs['Color'].default_value = (0.88, 0.88, 0.90, 1.0)
    bpy.ops.import_scene.gltf(filepath=e['glb'])
    frame = int(round(e['proof_time'] * 24))
    scene.frame_set(frame)
    dg = bpy.context.evaluated_depsgraph_get(); dg.update()
    objs = [o for o in bpy.data.objects if o.type in ('MESH', 'EMPTY')]
    # If no meshes (skeleton GLB), add joint proxies
    has_mesh = any(o.type == 'MESH' for o in objs)
    # Skeleton proxies: chain joints only -- fingers, .001 twists, Breast,
    # Pelvis, HeadTop clutter the read and are not motion joints.
    SKIP_SUB = ('Palm', 'Index', 'Middle', 'Ring', 'Pinky', 'Thumb', 'Finger',
                '.001', 'Breast', 'Pelvis', 'HeadTop')
    if not has_mesh:
        objs = [o for o in objs if not any(s in o.name for s in SKIP_SUB)]
        joint_objs = [o for o in objs]
        # joint objects are the imported nodes (exclude nothing; all are joints/proxies)
        sph_mat = mat_for('jointMat', (0.25, 0.32, 0.45))
        box_mat = mat_for('segMat', (0.62, 0.66, 0.72))
        for o in list(objs):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(0, 0, 0))
            s = bpy.context.active_object
            s.parent = o; s.matrix_parent_inverse.identity()
            s.location = (0, 0, 0)
            s.data.materials.append(sph_mat)
        for o in list(objs):
            for ch in list(o.children):
                if ch.type != 'EMPTY' and ch.type != 'MESH': continue
                if ch.name.startswith('proxy'): continue
                if any(s in ch.name for s in SKIP_SUB): continue
                loc = Vector(ch.location)
                L = loc.length
                if L < 0.01: continue
                bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
                b = bpy.context.active_object
                b.parent = o; b.matrix_parent_inverse.identity()
                b.location = tuple(loc/2)
                b.rotation_mode = 'QUATERNION'
                b.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(loc.normalized())
                b.scale = (0.05, 0.05, L)
                b.data.materials.append(box_mat)
        dg.update()
    # ground plane
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
    gp = bpy.context.active_object
    gm = mat_for('groundMat', (0.55, 0.55, 0.58)); gp.data.materials.append(gm)
    # sun
    bpy.ops.object.light_add(type='SUN', location=(3, -4, 6))
    sun = bpy.context.active_object; sun.data.energy = 3.0
    # bbox center of meshes/spheres (exclude ground plane)
    dg.update()
    pts = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or o is gp: continue
        try:
            mw = o.matrix_world
            for c in o.bound_box: pts.append(mw @ Vector(c))
        except Exception: pass
    if pts:
        center = sum(pts, Vector((0, 0, 0))) / len(pts)
    else:
        center = Vector((0, 0, 0.9))
    center.z = max(0.5, min(center.z, 1.2))
    bpy.ops.object.empty_add(location=tuple(center))
    tgt = bpy.context.active_object
    for cam_name in e['cameras']:
        bpy.ops.object.camera_add()
        cam = bpy.context.active_object
        if cam_name == 'front':
            cam.location = (center.x, center.y - 3.4, center.z + 0.4)
        else:
            cam.location = (center.x + 3.4, center.y, center.z + 0.4)
        look_at(cam, center)
        scene.camera = cam
        out = e['png_base'] + f"-{cam_name}.png"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        scene.render.filepath = out
        bpy.ops.render.render(write_still=True)
        print("RENDERED", out, "frame", frame, flush=True)
print("RENDER DONE", flush=True)
