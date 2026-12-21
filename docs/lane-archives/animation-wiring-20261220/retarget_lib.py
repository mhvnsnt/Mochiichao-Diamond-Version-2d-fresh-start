"""Retarget library: world-delta retarget + minimal glTF reader/writer.
Conventions:
- glTF space: Y-up, meters, character faces +Z, left = +X.
- Quaternions stored as (x, y, z, w) in glTF files; internally numpy (w, x, y, z)
  is avoided: functions take/return xyzw lists and convert via matrices.
- World-delta retarget: D = R_anim_world * R_rest_world^T per source joint.
  Target desired world = D * R_target_rest_world. Target local derived from
  parent desired worlds. This is REQUIRED (not local copy) because source
  rests carry a -90deg X root conversion and non-identity hips rest
  (quat hips rest quat x=0.79, w=0.61); local copy would pitch torsos ~104deg.
"""
import json, struct, math
import numpy as np

def q_to_mat(q):
    x, y, z, w = q
    n = math.sqrt(x*x + y*y + z*z + w*w) or 1.0
    x, y, z, w = x/n, y/n, z/n, w/n
    return np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def mat_to_q(R):
    # robust matrix->quat (xyzw)
    t = np.trace(R)
    if t > 0:
        s = math.sqrt(t+1.0)*2; w = 0.25*s
        x = (R[2,1]-R[1,2])/s; y = (R[0,2]-R[2,0])/s; z = (R[1,0]-R[0,1])/s
    elif R[0,0] > R[1,1] and R[0,0] > R[2,2]:
        s = math.sqrt(1.0+R[0,0]-R[1,1]-R[2,2])*2; w = (R[2,1]-R[1,2])/s
        x = 0.25*s; y = (R[0,1]+R[1,0])/s; z = (R[0,2]+R[2,0])/s
    elif R[1,1] > R[2,2]:
        s = math.sqrt(1.0+R[1,1]-R[0,0]-R[2,2])*2; w = (R[0,2]-R[2,0])/s
        x = (R[0,1]+R[1,0])/s; y = 0.25*s; z = (R[1,2]+R[2,1])/s
    else:
        s = math.sqrt(1.0+R[2,2]-R[0,0]-R[1,1])*2; w = (R[1,0]-R[0,1])/s
        x = (R[0,2]+R[2,0])/s; y = (R[1,2]+R[2,1])/s; z = 0.25*s
    q = np.array([x, y, z, w]); return (q/np.linalg.norm(q)).tolist()
def q_mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return [aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx,
            aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz]
def q_slerp(a, b, t):
    a = np.array(a, float); b = np.array(b, float)
    d = float(np.dot(a, b))
    if d < 0: b = -b; d = -d
    if d > 0.9995:
        q = a + t*(b-a); return (q/np.linalg.norm(q)).tolist()
    th = math.acos(min(1.0, d)); s = math.sin(th)
    return ((math.sin((1-t)*th)/s)*a + (math.sin(t*th)/s)*b).tolist()
IDENT_Q = [0.0, 0.0, 0.0, 1.0]

# ---------------- glTF reading ----------------
def load_gltf(path):
    data = open(path, 'rb').read()
    if data[:4] == b'glTF':
        clen, _ = struct.unpack('<II', data[12:20])
        j = json.loads(data[20:20+clen])
        off = 20+clen
        binchunk = b''
        if off + 8 <= len(data):
            blen, _ = struct.unpack('<II', data[off:off+8])
            binchunk = data[off+8:off+8+blen]
        return j, binchunk
    j = json.load(open(path))
    return j, open(path.replace('.gltf', '.bin'), 'rb').read()
def read_accessor(j, binchunk, idx):
    a = j['accessors'][idx]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    comp = {5126: ('f', 4), 5125: ('I', 4), 5123: ('H', 2), 5121: ('B', 1)}[a['componentType']]
    n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    fmt = '<' + comp[0]*(a['count']*n)
    vals = struct.unpack_from(fmt, binchunk, off)
    return [list(vals[i*n:(i+1)*n]) for i in range(a['count'])]
def skeleton_from_gltf(j):
    """name -> (parent_name, rest_trans, rest_quat); plus ordered node list."""
    parent = {}
    for i, n in enumerate(j['nodes']):
        for c in n.get('children', []): parent[c] = i
    skel = {}
    for i, n in enumerate(j['nodes']):
        name = n.get('name')
        if not name: continue
        p = parent.get(i)
        pname = j['nodes'][p].get('name') if p is not None else None
        skel[name] = (pname, list(n.get('translation', [0, 0, 0])),
                      list(n.get('rotation', IDENT_Q)))
    return skel
def rest_worlds(skel):
    """name -> (world_pos np3, world_rot mat3). skel order must be topological
    (parents before children); we iterate until all resolved."""
    out = {}
    pending = dict(skel)
    guard = 0
    while pending and guard < 10000:
        guard += 1
        for name in list(pending):
            pname, tr, q = pending[name]
            if pname is None or pname in out:
                if pname is None: pp, pr = np.zeros(3), np.eye(3)
                else: pp, pr = out[pname]
                R = q_to_mat(q)
                out[name] = (pp + pr @ np.array(tr, float), pr @ R)
                del pending[name]
    if pending: raise ValueError(f"unresolved skeleton parents: {list(pending)}")
    return out
def anim_worlds(skel, rest_w, anim_rot, anim_trans):
    """anim_rot/trans: name -> local quat/trans override for this frame.
    Returns name -> (world_pos, world_rot)."""
    out = {}
    pending = dict(skel)
    guard = 0
    while pending and guard < 10000:
        guard += 1
        for name in list(pending):
            pname, tr, q = pending[name]
            if pname is None or pname in out:
                if pname is None: pp, pr = np.zeros(3), np.eye(3)
                else: pp, pr = out[pname]
                lq = anim_rot.get(name, q); lt = anim_trans.get(name, tr)
                R = q_to_mat(lq)
                out[name] = (pp + pr @ np.array(lt, float), pr @ R)
                del pending[name]
    return out

def sample_channel(times, values, t, is_rot):
    """Interpolate one sampler at time t (clamped)."""
    if len(times) == 1: return values[0]
    if t <= times[0]: return values[0]
    if t >= times[-1]: return values[-1]
    import bisect
    i = bisect.bisect_right(times, t) - 1
    f = (t - times[i]) / (times[i+1] - times[i]) if times[i+1] > times[i] else 0.0
    if is_rot: return q_slerp(values[i], values[i+1], f)
    return [values[i][k] + f*(values[i+1][k]-values[i][k]) for k in range(len(values[i]))]

def extract_gltf_anim(j, binchunk, anim_name):
    """Returns (times_for_rot_channels dict, channels) where channels:
    (node_name, path) -> (times, values)."""
    anim = [a for a in j['animations'] if a['name'] == anim_name]
    if not anim: raise ValueError(f"animation {anim_name} not found")
    anim = anim[0]
    ch = {}
    for c in anim['channels']:
        node = j['nodes'][c['target']['node']].get('name')
        path = c['target']['path']
        s = anim['samplers'][c['sampler']]
        times = [v[0] for v in read_accessor(j, binchunk, s['input'])]
        vals = read_accessor(j, binchunk, s['output'])
        ch[(node, path)] = (times, vals)
    return ch

# ---------------- Blender-space conversion ----------------
# Blender (x, y, z) with Z up -> glTF (x, z, -y) with Y up.
C_B2G = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)
def blender_pos_to_gltf(p):
    return (C_B2G @ np.array(p, float)).tolist()
def blender_quat_to_gltf(q):
    # q is xyzw in Blender space; convert rotation matrix basis
    R = q_to_mat(q)
    return mat_to_q(C_B2G @ R @ C_B2G.T)

# ---------------- target skeletons ----------------
def human_skeleton():
    # (name, parent, translation). All rest rotations identity. Faces +Z, left=+X.
    spec = [
        ('Root', None, [0, 0, 0]),
        ('Hips', 'Root', [0, 0.95, 0]),
        ('Spine', 'Hips', [0, 0.14, 0]),
        ('Chest', 'Spine', [0, 0.26, 0]),
        ('Neck', 'Chest', [0, 0.24, 0]),
        ('Head', 'Neck', [0, 0.14, 0]),
        ('LeftShoulder', 'Chest', [0.21, 0.20, 0]),
        ('LeftArm', 'LeftShoulder', [0.05, -0.03, 0]),
        ('LeftForeArm', 'LeftArm', [0, -0.30, 0]),
        ('LeftHand', 'LeftForeArm', [0, -0.28, 0]),
        ('RightShoulder', 'Chest', [-0.21, 0.20, 0]),
        ('RightArm', 'RightShoulder', [-0.05, -0.03, 0]),
        ('RightForeArm', 'RightArm', [0, -0.30, 0]),
        ('RightHand', 'RightForeArm', [0, -0.28, 0]),
        ('LeftUpLeg', 'Hips', [0.10, -0.02, 0]),
        ('LeftLeg', 'LeftUpLeg', [0, -0.44, 0]),
        ('LeftFoot', 'LeftLeg', [0, -0.42, 0]),
        ('LeftToeBase', 'LeftFoot', [0, -0.06, 0.10]),
        ('RightUpLeg', 'Hips', [-0.10, -0.02, 0]),
        ('RightLeg', 'RightUpLeg', [0, -0.44, 0]),
        ('RightFoot', 'RightLeg', [0, -0.42, 0]),
        ('RightToeBase', 'RightFoot', [0, -0.06, 0.10]),
    ]
    return {n: (p, t, list(IDENT_Q)) for n, p, t in spec}

def rig_skeleton_from_glb(path):
    """Skeleton nodes of a rigged GLB: rig-root node + skin joints only,
    preserving original local TRS and parentage (re-parented to rig root if
    an intermediate non-joint parent existed)."""
    j, _ = load_gltf(path)
    skin = j['skins'][0]
    joints = set(skin['joints'])
    parent = {}
    for i, n in enumerate(j['nodes']):
        for c in n.get('children', []): parent[c] = i
    # rig root: topmost ancestor of first joint that is not itself a joint
    def ancestors(idx):
        chain = []
        x = idx
        while x in parent:
            x = parent[x]; chain.append(x)
        return chain
    root_idx = None
    for ji in skin['joints']:
        for a in ancestors(ji):
            if a not in joints: root_idx = a
    # root node = scene root (name 'rig' / 'GabuRig')
    scene_root = j['scenes'][0]['nodes'][0] if j.get('scenes') else root_idx
    root_name = j['nodes'][scene_root].get('name')
    skel = {root_name: (None, list(j['nodes'][scene_root].get('translation', [0, 0, 0])),
                        list(j['nodes'][scene_root].get('rotation', IDENT_Q)))}
    for ji in skin['joints']:
        n = j['nodes'][ji]; name = n.get('name')
        p = parent.get(ji)
        pname = j['nodes'][p].get('name') if p is not None and p in joints else root_name
        skel[name] = (pname, list(n.get('translation', [0, 0, 0])),
                      list(n.get('rotation', IDENT_Q)))
    return skel, root_name

# ---------------- source -> canonical slot maps ----------------
# Values: canonical slot -> source joint name. 'CHEST_TERM' handled specially:
# Chest slot follows the TERMINAL spine joint's world delta (folding).
QUAT_MAP = {'Hips': 'DEF-hips', 'Spine': 'DEF-spine.001', 'Chest': 'DEF-spine.003',
            'Neck': 'DEF-neck', 'Head': 'DEF-head',
            'LeftShoulder': 'DEF-shoulder.L', 'LeftArm': 'DEF-upper_arm.L',
            'LeftForeArm': 'DEF-forearm.L', 'LeftHand': 'DEF-hand.L',
            'RightShoulder': 'DEF-shoulder.R', 'RightArm': 'DEF-upper_arm.R',
            'RightForeArm': 'DEF-forearm.R', 'RightHand': 'DEF-hand.R',
            'LeftUpLeg': 'DEF-thigh.L', 'LeftLeg': 'DEF-shin.L', 'LeftFoot': 'DEF-foot.L',
            'LeftToeBase': 'DEF-toe.L', 'RightUpLeg': 'DEF-thigh.R', 'RightLeg': 'DEF-shin.R',
            'RightFoot': 'DEF-foot.R', 'RightToeBase': 'DEF-toe.R'}
UAL_MAP = {'Hips': 'mixamorig:Hips', 'Spine': 'mixamorig:Spine', 'Chest': 'mixamorig:Spine2',
           'Neck': 'mixamorig:Neck', 'Head': 'mixamorig:Head',
           'LeftShoulder': 'mixamorig:LeftShoulder', 'LeftArm': 'mixamorig:LeftArm',
           'LeftForeArm': 'mixamorig:LeftForeArm', 'LeftHand': 'mixamorig:LeftHand',
           'RightShoulder': 'mixamorig:RightShoulder', 'RightArm': 'mixamorig:RightArm',
           'RightForeArm': 'mixamorig:RightForeArm', 'RightHand': 'mixamorig:RightHand',
           'LeftUpLeg': 'mixamorig:LeftUpLeg', 'LeftLeg': 'mixamorig:LeftLeg',
           'LeftFoot': 'mixamorig:LeftFoot', 'LeftToeBase': 'mixamorig:LeftToeBase',
           'RightUpLeg': 'mixamorig:RightUpLeg', 'RightLeg': 'mixamorig:RightLeg',
           'RightFoot': 'mixamorig:RightFoot', 'RightToeBase': 'mixamorig:RightToeBase'}
CMU_MAP = {'Hips': 'Hips', 'Spine': 'LowerBack', 'Chest': 'Spine2',
           'Neck': 'Neck', 'Head': 'Head',
           'LeftShoulder': 'LeftShoulder', 'LeftArm': 'LeftArm',
           'LeftForeArm': 'LeftForeArm', 'LeftHand': 'LeftHand',
           'RightShoulder': 'RightShoulder', 'RightArm': 'RightArm',
           'RightForeArm': 'RightForeArm', 'RightHand': 'RightHand',
           'LeftUpLeg': 'LeftUpLeg', 'LeftLeg': 'LeftLeg', 'LeftFoot': 'LeftFoot',
           'LeftToeBase': 'LeftToeBase', 'RightUpLeg': 'RightUpLeg', 'RightLeg': 'RightLeg',
           'RightFoot': 'RightFoot', 'RightToeBase': 'RightToeBase'}
def fbx_map(side):
    # side 'l'/'r'
    o = 'Left' if side == 'l' else 'Right'
    return {f'{o}Shoulder': f'{side}Collar', f'{o}Arm': f'{side}Shldr',
            f'{o}ForeArm': f'{side}ForeArm', f'{o}Hand': f'{side}Hand',
            f'{o}UpLeg': f'{side}Thigh', f'{o}Leg': f'{side}Shin', f'{o}Foot': f'{side}Foot'}
FBX_MAP = {'Hips': 'hip', 'Spine': 'abdomen', 'Chest': 'chest', 'Neck': 'neck', 'Head': 'head',
           **fbx_map('l'), **fbx_map('r')}
# FBX has no toe bone: ToeBase copies Foot (decided, documented).
FBX_TOE_COPY = {'LeftToeBase': 'LeftFoot', 'RightToeBase': 'RightFoot'}
# Canonical -> creature rig joint
GABU_MAP = {s: s for s in ['Hips', 'Spine', 'Chest', 'Neck', 'Head', 'LeftShoulder',
    'LeftArm', 'LeftForeArm', 'LeftHand', 'RightShoulder', 'RightArm', 'RightForeArm',
    'RightHand', 'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToeBase', 'RightUpLeg',
    'RightLeg', 'RightFoot', 'RightToeBase']}
DORO_MAP = {'Hips': 'Hips', 'Spine': 'Spine', 'Chest': 'Spine2', 'Neck': 'Neck', 'Head': 'Head',
    'LeftShoulder': 'LeftShoulder', 'LeftArm': 'LeftArm', 'LeftForeArm': 'LeftForeArm',
    'LeftHand': 'LeftHand', 'RightShoulder': 'RightShoulder', 'RightArm': 'RightArm',
    'RightForeArm': 'RightForeArm', 'RightHand': 'RightHand',
    'LeftUpLeg': 'LeftUpLeg', 'LeftLeg': 'LeftLeg', 'LeftFoot': 'LeftFoot',
    'LeftToeBase': 'LeftToeBase', 'RightUpLeg': 'RightUpLeg', 'RightLeg': 'RightLeg',
    'RightFoot': 'RightFoot', 'RightToeBase': 'RightToeBase'}
