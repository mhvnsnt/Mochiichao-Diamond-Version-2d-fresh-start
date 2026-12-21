import bpy, sys
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
bpy.ops.import_scene.fbx(filepath="staging-cape-jones/3d-assets/animation/mocap-sit/113_15.fbx")
arms=[o for o in bpy.data.objects if o.type=='ARMATURE']
print("ARMATURES",[(o.name,len(o.pose.bones)) for o in arms])
arm=max(arms,key=lambda o: len(o.pose.bones))
print("BONES",[b.name for b in arm.pose.bones])
act=arm.animation_data.action if arm.animation_data else None
print("ACTION", act.name if act else None, tuple(act.frame_range) if act else None)
bpy.context.view_layer.objects.active=arm
# sample every 5 frames: hip height (world z of hip bone head), foot heights, knee bend approx via thigh-shin angle
def wpos(b):
    return arm.matrix_world @ b.head
lo,hi=[int(x) for x in act.frame_range]
for f in range(lo,hi+1,5):
    bpy.context.scene.frame_set(f); bpy.context.view_layer.update()
    pb={b.name:b for b in arm.pose.bones}
    # find hip-like bone
    hip=None
    for cand in ("hip","Hips","hips"):
        if cand in pb: hip=pb[cand]
    if hip is None: hip=list(pb.values())[0]
    hw=wpos(hip)
    # feet
    feet=[]
    for n,b in pb.items():
        if 'foot' in n.lower() or 'Foot' in n: feet.append((n,round(wpos(b).z,1)))
    print(f"F{f} hipZ={hw.z:.1f} hip=({hw.x:.1f},{hw.y:.1f},{hw.z:.1f}) feet={feet}")
