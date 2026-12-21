import json, struct, math
import numpy as np
path = "/home/hatch/workspace/mochiichao-work/western-heart-anims/staging-ual2/public/motion/ual/UAL2_Standard.glb"
data = open(path,'rb').read()
magic, ver, length = struct.unpack('<4sII', data[:12])
assert magic == b'glTF', magic
off = 12; chunks = {}
while off < len(data):
    clen, ctype = struct.unpack('<II', data[off:off+8]); off += 8
    chunks[ctype] = data[off:off+clen]; off += clen
g = json.loads(chunks[0x4E4F534A]); binchunk = chunks[0x004E4942]
print("animations:", [a.get('name') for a in g.get('animations',[])])
print("nodes:", [n.get('name') for n in g.get('nodes',[])])
CT = {5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
NC = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def accessor(i):
    a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]
    base = bv.get('byteOffset',0) + a.get('byteOffset',0)
    n = NC[a['type']]; fmt = '<' + CT[a['componentType']]* (a['count']*n)
    vals = struct.unpack(fmt, binchunk[base:base+struct.calcsize(fmt)])
    return np.array(vals, dtype=float).reshape(a['count'], n)
anim = next(a for a in g['animations'] if a.get('name')=='Idle_No_Loop')
print("anim channels:", len(anim['channels']), "samplers:", len(anim['samplers']))
targets = {}
for ch in anim['channels']:
    s = anim['samplers'][ch['sampler']]
    t = accessor(s['input']).flatten(); v = accessor(s['output'])
    targets.setdefault(ch['target']['node'], {})[ch['target']['path']] = (t, v)
    print(f"node {ch['target']['node']} ({g['nodes'][ch['target']['node']].get('name')}) path {ch['target']['path']}: {len(t)} keys t={t[0]:.3f}..{t[-1]:.3f}")
# head node search
for idx, node in enumerate(g['nodes']):
    nm = (node.get('name') or '').lower()
    if 'head' in nm or 'neck' in nm:
        print("HEAD/NECK candidate", idx, node.get('name'), "in anim:", idx in targets)
        if idx in targets and 'rotation' in targets[idx]:
            t, q = targets[idx]['rotation']
            # q is x,y,z,w
            q = q / np.linalg.norm(q, axis=1, keepdims=True)
            # angle from first frame
            dot = np.clip(np.abs(np.sum(q * q[0], axis=1)), 0, 1)
            ang = np.degrees(2*np.arccos(dot))
            # yaw approx: extract euler YXZ? use quaternion -> yaw around Y via standard formula (x,y,z,w), yaw = atan2(2(wy+xz), 1-2(y^2+z^2))? use scipy-free: yaw about Y
            x,y,z,w = q[:,0],q[:,1],q[:,2],q[:,3]
            yaw = np.degrees(np.arctan2(2*(w*y + x*z), 1 - 2*(y*y + z*z)))
            yaw_rel = yaw - yaw[0]
            # unwrap
            yaw_u = np.degrees(np.unwrap(np.radians(yaw_rel)))
            print(f"  frames={len(t)} dur={t[-1]:.3f}s max_angle_from_first={ang.max():.2f}deg at t={t[ang.argmax()]:.3f} yaw_range={yaw_u.max()-yaw_u.min():.2f}deg min={yaw_u.min():.2f} max={yaw_u.max():.2f}")
            # count yaw sign reversals of diff (oscillation)
            d = np.diff(yaw_u); sgn = np.sign(d[np.abs(d)>0.05])
            reversals = int(np.sum(sgn[1:] != sgn[:-1])) if len(sgn)>1 else 0
            print(f"  yaw reversals(>0.05deg steps)={reversals} yaw series sample:", np.round(yaw_u[::max(1,len(yaw_u)//12)],2).tolist())
            print(f"  angle series sample:", np.round(ang[::max(1,len(ang)//12)],2).tolist())
