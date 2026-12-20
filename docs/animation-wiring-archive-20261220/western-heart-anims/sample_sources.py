"""Blender sampler: BVH + FBX staged sources -> world pos/quat JSON cache.
Run: blender -b --python sample_sources.py -- <job.json> <outdir>
Space: Blender space (Z-up). Builder converts to glTF space.
Rest pose: pose cleared via matrix_basis identity, then evaluated.
Frame numbers: BVH/FBX action frames as imported (1-based, verified on
02_01 BVH and 144_05 FBX: action range matches manifest frames).
"""
import bpy, json, sys, os
from mathutils import Matrix

argv = sys.argv[sys.argv.index('--')+1:]
job_path, outdir = argv[0], argv[1]
jobs = json.load(open(job_path))

def clear():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for coll in (bpy.data.actions, bpy.data.meshes, bpy.data.armatures):
        for x in list(coll):
            try: coll.remove(x)
            except Exception: pass

for job in jobs:
    path, kind = job['file'], job['kind']
    out_path = os.path.join(outdir, job['cache'])
    if os.path.exists(out_path):
        print("SKIP cached", out_path); continue
    clear()
    if kind == 'bvh':
        bpy.ops.import_anim.bvh(filepath=path, rotate_mode='QUATERNION')
    else:
        bpy.ops.import_scene.fbx(filepath=path)
    arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
    if not arms:
        print("NO ARMATURE", path); continue
    arm = arms[0]
    bones = [b.name for b in arm.data.bones]
    parents = {}
    for b in arm.data.bones:
        parents[b.name] = b.parent.name if b.parent else None
    want = [b for b in job['bones'] if b in bones]
    missing = [b for b in job['bones'] if b not in bones]
    dg = bpy.context.evaluated_depsgraph_get()
    # resolve clip frame ranges (None -> action range)
    clips = []
    for c in job['clips']:
        if c['start'] is None:
            acts = [a for a in bpy.data.actions]
            fr = acts[0].frame_range if acts else (1, 250)
            c = dict(c, start=int(fr[0]), end=int(fr[1]))
        clips.append(c)
    frames_needed = set()
    for c in clips:
        f = c['start']
        while f <= c['end']:
            frames_needed.add(f); f += c['step']
    frames = {}
    for f in sorted(frames_needed):
        bpy.context.scene.frame_set(f); dg.update()
        fd = {}
        for bn in want:
            pb = arm.pose.bones[bn]
            m = pb.matrix
            q = m.to_quaternion()
            fd[bn] = {'pos': [round(v, 5) for v in m.translation],
                      'quat': [round(v, 6) for v in (q.w, q.x, q.y, q.z)]}
        frames[str(f)] = fd
    # rest pose
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.scene.frame_set(1); dg.update()
    rest = {}
    for bn in want:
        pb = arm.pose.bones[bn]; m = pb.matrix; q = m.to_quaternion()
        rest[bn] = {'pos': [round(v, 5) for v in m.translation],
                    'quat': [round(v, 6) for v in (q.w, q.x, q.y, q.z)]}
    rec = {'file': path, 'kind': kind, 'space': 'blender',
           'bones': want, 'missing_bones': missing, 'parents': parents,
           'clips': clips, 'rest': rest, 'frames': frames}
    json.dump(rec, open(out_path, 'w'))
    print("WROTE", out_path, "frames", len(frames), "bones", len(want), "missing", missing)
print("SAMPLER DONE")
