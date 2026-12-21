"""Build retargeted GLBs from manifest + GLB sources + Blender sample cache.
Outputs: retargeted/<rig>/<action>-<clip-id>.glb (+ *-rm.glb for RM twins),
retarget-manifest.json (eye_check pending until render review),
render_list.json.
Method: world-delta retarget (see retarget_lib.py docstring).
Rulings (documented in retarget_notes_decisions.md + manifest):
 - Spine: first spine joint -> Spine slot; Chest slot follows TERMINAL spine
   joint's world delta (all intermediate spine motion folded into Chest).
   Quat: spine.001 -> Spine, spine.003 -> Chest. CMU: LowerBack -> Spine,
   Spine2 -> Chest (Spine/Spine1 folded). UAL: Spine -> Spine, Spine2 -> Chest.
   FBX: abdomen -> Spine, chest -> Chest.
 - Root motion: default in-place (hips X/Z delta stripped, Y kept);
   RM twins also get a *-rm.glb with full root translation.
 - Fingers/eyes/hip-helpers dropped; FBX ToeBase copies Foot rotation.
 - Floor correction: per-frame hips lift so lowest foot/toe never goes below
   y=0 (skipped for swim/swim-idle, which have no floor).
"""
import json, re, os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from retarget_lib import (q_to_mat, mat_to_q, q_slerp, IDENT_Q, load_gltf,
    read_accessor, skeleton_from_gltf, rest_worlds, anim_worlds,
    extract_gltf_anim, sample_channel, blender_pos_to_gltf, blender_quat_to_gltf,
    human_skeleton, rig_skeleton_from_glb, QUAT_MAP, UAL_MAP, CMU_MAP, FBX_MAP,
    FBX_TOE_COPY, GABU_MAP, DORO_MAP)

BASE = '/home/hatch/workspace/mochiichao-work/western-heart-anims/'
OUT = os.path.join(BASE, 'retargeted')
W = BASE
MANIFEST = json.load(open(os.path.join(BASE, 'wiring-manifest.json')))
CLIPS = MANIFEST['clips']
CREATURE_ACTIONS = {'idle', 'walk', 'run', 'jog', 'crouch', 'crouch-walk', 'guard',
    'guard-sword', 'hit', 'hit-knockback', 'faint', 'rise', 'jump', 'jump-start',
    'jump-land', 'roll', 'attack-punch', 'attack-karate-kick', 'attack-front-kick',
    'attack-roundhouse-kick', 'attack-knee', 'attack-spin', 'attack-spin-kick',
    'attack-jump-kick', 'attack-block', 'attack-mixed', 'attack-hook',
    'attack-hook-recover', 'attack-sword', 'attack-sword-dash', 'attack-sword-heavy',
    'attack-sword-recover', 'attack-sword-combo', 'attack-shield-bash', 'shield-dash',
    'shield-break', 'attack-zombie-scratch'}
SKIP_FLOOR = {'swim', 'swim-idle'}

def topo_order(skel):
    depth = {}
    def d(n):
        if n in depth: return depth[n]
        p = skel[n][0]
        depth[n] = 0 if p is None else d(p) + 1
        return depth[n]
    return sorted(skel, key=lambda n: (d(n), n))

def parse_frames(c):
    fr = c.get('frames')
    if fr is None: return None, None, None
    mm = re.search(r'(\d+)\s*-\s*(\d+)', fr)
    pv = re.search(r'preview\s+(\d+)', fr)
    return ((int(mm.group(1)), int(mm.group(2)),
             int(pv.group(1)) if pv else None) if mm else (None, None, None))

# ---------- source data providers ----------
class GLBSource:
    def __init__(self, path, anim_name):
        self.j, self.bin = load_gltf(path)
        # skeleton = subtree under node named 'root'
        root_idx = [i for i, n in enumerate(self.j['nodes']) if n.get('name') == 'root'][0]
        keep = set()
        stack = [root_idx]
        while stack:
            i = stack.pop(); keep.add(i)
            stack.extend(self.j['nodes'][i].get('children', []))
        parent = {}
        for i, n in enumerate(self.j['nodes']):
            for ch in n.get('children', []): parent[ch] = i
        self.skel = {}
        for i in keep:
            n = self.j['nodes'][i]; name = n.get('name')
            p = parent.get(i)
            pname = self.j['nodes'][p].get('name') if p in keep else None
            self.skel[name] = (pname, list(n.get('translation', [0, 0, 0])),
                               list(n.get('rotation', IDENT_Q)))
        self.rest_w = rest_worlds(self.skel)
        self.ch = extract_gltf_anim(self.j, self.bin, anim_name)
        # output times: hips rotation channel times (dense keys); fallback for
        # near-static clips (all channels 2-key): [0, tmax] preserves duration
        self.times = None
        for (node, path), (times, vals) in self.ch.items():
            if path == 'rotation' and len(times) > 2:
                self.times = times; break
        if self.times is None:
            tmax = 0.0
            for (node, path), (times, vals) in self.ch.items():
                if times: tmax = max(tmax, times[-1])
            self.times = [0.0, tmax] if tmax > 0 else [0.0]
        self.fps = (len(self.times)-1)/(self.times[-1]-self.times[0]) if len(self.times) > 1 and self.times[-1] > 0 else 24.0
    def frame(self, t):
        rot, trans = {}, {}
        for (node, path), (times, vals) in self.ch.items():
            if path == 'rotation': rot[node] = sample_channel(times, vals, t, True)
            elif path == 'translation': trans[node] = sample_channel(times, vals, t, False)
        w = anim_worlds(self.skel, self.rest_w, rot, trans)
        return {n: (p, R) for n, (p, R) in w.items()}

class CacheSource:
    def __init__(self, cache, clip):
        self.cache = cache; self.clip = clip
        # rest worlds in glTF space
        self.rest_w = {}
        for bn, v in cache['rest'].items():
            q = blender_quat_to_gltf([v['quat'][1], v['quat'][2], v['quat'][3], v['quat'][0]])
            self.rest_w[bn] = (np.array(blender_pos_to_gltf(v['pos'])), q_to_mat(q))
        self.step = clip['step']
        self.frames = [f for f in range(clip['start'], clip['end']+1, clip['step'])]
        self.fps = clip['fps']
        self.times = [(f - clip['start'])/self.fps for f in self.frames]
    def frame(self, idx):
        f = self.frames[idx]
        fd = self.cache['frames'][str(f)]
        out = {}
        for bn, v in fd.items():
            q = blender_quat_to_gltf([v['quat'][1], v['quat'][2], v['quat'][3], v['quat'][0]])
            out[bn] = (np.array(blender_pos_to_gltf(v['pos'])), q_to_mat(q))
        return out

# ---------- aim retarget (v2) ----------
# Aim slot -> (source joint A, source joint B, source ref joint).
# Segment direction = world(B) - world(A); twist ref = ref joint world X axis.
# This replaces pure world-delta for chain joints: world-delta fails when the
# source rest pose differs from the target rest (source arms rest sideways in
# a T-pose, target arms hang down) -- the delta then double-applies the rest
# difference and arms stick out sideways (pilot walk proof). Aim transfers
# segment directions exactly for every family regardless of rest pose.
def _aim_maps(prefix_side):
    pass
def quat_aim():
    m = {}
    for s, a, b, r in [('Spine', 'DEF-spine.001', 'DEF-spine.002', 'DEF-spine.001'),
                       ('Chest', 'DEF-spine.003', 'DEF-neck', 'DEF-spine.003'),
                       ('Neck', 'DEF-neck', 'DEF-head', 'DEF-neck'),
                       ('Head', 'DEF-neck', 'DEF-head', 'DEF-head')]:
        m[s] = (a, b, r)
    for side, suf in [('Left', '.L'), ('Right', '.R')]:
        m[side+'Arm'] = (f'DEF-upper_arm{suf}', f'DEF-forearm{suf}', f'DEF-upper_arm{suf}')
        m[side+'ForeArm'] = (f'DEF-forearm{suf}', f'DEF-hand{suf}', f'DEF-forearm{suf}')
        m[side+'UpLeg'] = (f'DEF-thigh{suf}', f'DEF-shin{suf}', f'DEF-thigh{suf}')
        m[side+'Leg'] = (f'DEF-shin{suf}', f'DEF-foot{suf}', f'DEF-shin{suf}')
        m[side+'Foot'] = (f'DEF-foot{suf}', f'DEF-toe{suf}', f'DEF-foot{suf}')
    return m
def mixamo_aim(pfx):
    m = {'Spine': (pfx+'Spine', pfx+'Spine1', pfx+'Spine'),
         'Chest': (pfx+'Spine2', pfx+'Neck', pfx+'Spine2'),
         'Neck': (pfx+'Neck', pfx+'Head', pfx+'Neck'),
         'Head': (pfx+'Neck', pfx+'Head', pfx+'Head')}
    for side in ('Left', 'Right'):
        m[side+'Arm'] = (pfx+side+'Arm', pfx+side+'ForeArm', pfx+side+'Arm')
        m[side+'ForeArm'] = (pfx+side+'ForeArm', pfx+side+'Hand', pfx+side+'ForeArm')
        m[side+'UpLeg'] = (pfx+side+'UpLeg', pfx+side+'Leg', pfx+side+'UpLeg')
        m[side+'Leg'] = (pfx+side+'Leg', pfx+side+'Foot', pfx+side+'Leg')
        m[side+'Foot'] = (pfx+side+'Foot', pfx+side+'ToeBase', pfx+side+'Foot')
    return m
def cmu_aim():
    m = {'Spine': ('LowerBack', 'Spine', 'LowerBack'),
         'Chest': ('Spine2', 'Neck', 'Spine2'),
         'Neck': ('Neck', 'Head', 'Neck'),
         'Head': ('Neck', 'Head', 'Head')}
    for side in ('Left', 'Right'):
        m[side+'Arm'] = (side+'Arm', side+'ForeArm', side+'Arm')
        m[side+'ForeArm'] = (side+'ForeArm', side+'Hand', side+'ForeArm')
        m[side+'UpLeg'] = (side+'UpLeg', side+'Leg', side+'UpLeg')
        m[side+'Leg'] = (side+'Leg', side+'Foot', side+'Leg')
        m[side+'Foot'] = (side+'Foot', side+'ToeBase', side+'Foot')
    return m
def fbx_aim():
    m = {'Spine': ('abdomen', 'chest', 'abdomen'),
         'Chest': ('chest', 'neck', 'chest'),
         'Neck': ('neck', 'head', 'neck'),
         'Head': ('neck', 'head', 'head')}
    for side, p in [('Left', 'l'), ('Right', 'r')]:
        m[side+'Arm'] = (p+'Shldr', p+'ForeArm', p+'Shldr')
        m[side+'ForeArm'] = (p+'ForeArm', p+'Hand', p+'ForeArm')
        m[side+'UpLeg'] = (p+'Thigh', p+'Shin', p+'Thigh')
        m[side+'Leg'] = (p+'Shin', p+'Foot', p+'Shin')
        m[side+'Foot'] = (p+'Shin', p+'Foot', p+'Foot')  # no toe bone: foot dir = leg dir
    return m
QUAT_AIM = quat_aim(); UAL_AIM = mixamo_aim('mixamorig:'); CMU_AIM = cmu_aim(); FBX_AIM = fbx_aim()
SEG_CHILD_HUMAN = {'Spine': 'Chest', 'Chest': 'Neck', 'Neck': 'Head', 'Head': None,
    'LeftArm': 'LeftForeArm', 'LeftForeArm': 'LeftHand', 'LeftUpLeg': 'LeftLeg',
    'LeftLeg': 'LeftFoot', 'LeftFoot': 'LeftToeBase', 'RightArm': 'RightForeArm',
    'RightForeArm': 'RightHand', 'RightUpLeg': 'RightLeg', 'RightLeg': 'RightFoot',
    'RightFoot': 'RightToeBase'}
SEG_CHILD_DORO = {'Spine': 'Spine1', 'Spine2': 'Neck', 'Neck': 'Head', 'Head': 'HeadTop',
    'LeftShoulder': 'LeftArm', 'LeftArm': 'LeftForeArm', 'LeftForeArm': 'LeftHand',
    'LeftUpLeg': 'LeftLeg', 'LeftLeg': 'LeftFoot', 'LeftFoot': 'LeftToeBase',
    'RightShoulder': 'RightArm', 'RightArm': 'RightForeArm', 'RightForeArm': 'RightHand',
    'RightUpLeg': 'RightLeg', 'RightLeg': 'RightFoot', 'RightFoot': 'RightToeBase'}

def build_aim_matrix(p, ref_x, d_t):
    """Rotation R with R @ d_t = p, twist from ref_x (world X of ref joint)."""
    p = np.array(p, float); n = np.linalg.norm(p)
    if n < 1e-6: return None
    p = p / n
    d = np.array(d_t, float); d = d / np.linalg.norm(d)
    ref = np.array(ref_x, float)
    pu = ref - np.dot(ref, p) * p
    if np.linalg.norm(pu) < 1e-4:
        ref = np.array([0.0, 0.0, 1.0]); pu = ref - np.dot(ref, p) * p
    pu = pu / np.linalg.norm(pu)
    pw = np.cross(pu, p)
    a = np.array([1.0, 0.0, 0.0]) if abs(d[0]) < 0.9 else np.array([0.0, 0.0, 1.0])
    ut = a - np.dot(a, d) * d; ut = ut / np.linalg.norm(ut)
    wt = np.cross(ut, d)
    return np.outer(pu, ut) + np.outer(p, d) + np.outer(pw, wt)

# ---------- retarget core ----------
def retarget_clip(src, src_map, src_hips_name, target_skel, target_map,
                  tail_map, hips_height_scale_target, rm=False, skip_floor=False,
                  aim_map=None, seg_child=None):
    """src: provider with .rest_w, .times, .frame(i or t).
    src_map: canonical slot -> source joint. target_map: canonical slot -> rig joint.
    tail_map: rig tail joint -> sway factor. Returns dict with times, joint local
    quats {rig_joint: [xyzw...]}, hips translations, max_floor_lift, n_frames."""
    tgt_rest_w = rest_worlds(target_skel)
    order = topo_order(target_skel)
    # inverse map: rig joint -> canonical slot
    rig_to_slot = {v: k for k, v in target_map.items()}
    src_rest_hips_y = src.rest_w[src_hips_name][0][1]
    tgt_rest_hips_y = tgt_rest_w[target_map['Hips']][0][1]
    scale = tgt_rest_hips_y / src_rest_hips_y if src_rest_hips_y else 1.0
    n = len(src.times)
    joint_quats = {j: [] for j in target_skel}
    hips_trans = []
    max_lift = 0.0
    feet_rig = [target_map[s] for s in ('LeftFoot', 'RightFoot', 'LeftToeBase', 'RightToeBase') if s in target_map]
    for i in range(n):
        w = src.frame(src.times[i] if isinstance(src, GLBSource) else i)
        # source world deltas
        D = {}
        for slot, sj in src_map.items():
            if sj not in w or sj not in src.rest_w: continue
            D[slot] = w[sj][1] @ src.rest_w[sj][1].T
        # FBX toe copy
        for toe, foot in FBX_TOE_COPY.items():
            if toe not in D and foot in D: D[toe] = D[foot]
        # desired worlds: aim joints from segment directions, others by
        # world-delta (shoulders/hands/toes/hips: only their own small boxes
        # depend on it, children are aim-built and compensate in locals).
        desired = {}
        # target local segment dirs (child offset direction in joint frame)
        for j in order:
            if j in rig_to_slot:
                slot = rig_to_slot[j]
                if aim_map and slot in aim_map:
                    ja, jb, jr = aim_map[slot]
                    if ja in w and jb in w and jr in w:
                        seg = w[jb][0] - w[ja][0]
                        child = (seg_child or {}).get(j)
                        if child and child in target_skel:
                            dt = np.array(target_skel[child][1], float)
                        else:
                            dt = np.array([0.0, 1.0, 0.0])
                        if np.linalg.norm(dt) < 1e-6: dt = np.array([0.0, 1.0, 0.0])
                        refx = w[jr][1] @ np.array([1.0, 0.0, 0.0])
                        R = build_aim_matrix(seg, refx, dt)
                        desired[j] = R if R is not None else tgt_rest_w[j][1]
                    else:
                        desired[j] = D[slot] @ tgt_rest_w[j][1] if slot in D else tgt_rest_w[j][1]
                else:
                    desired[j] = D[slot] @ tgt_rest_w[j][1] if slot in D else tgt_rest_w[j][1]
            else:
                desired[j] = tgt_rest_w[j][1]
        # tails AFTER the loop: sway from the effective Chest delta (Chest
        # desired is computed in the loop above, tails are not its children).
        chest_rig = target_map.get('Chest')
        if chest_rig in desired and chest_rig in tgt_rest_w:
            dchest = desired[chest_rig] @ tgt_rest_w[chest_rig][1].T
            qc = mat_to_q(dchest)
            for j, f in tail_map.items():
                if j in desired:
                    desired[j] = q_to_mat(q_slerp(IDENT_Q, qc, f)) @ tgt_rest_w[j][1]
        # dorowani Spine1 special: follow Spine
        if 'Spine1' in desired and target_map.get('Spine') in desired:
            # only when Spine1 is not itself a mapped joint
            if 'Spine1' not in rig_to_slot:
                desired['Spine1'] = desired[target_map['Spine']]
        # local quats
        local = {}
        for j in order:
            p = target_skel[j][0]
            pw = desired[p] if p is not None else np.eye(3)
            local[j] = mat_to_q(pw.T @ desired[j])
        # hips translation
        hips_pos_anim = w[src_hips_name][0]
        hips_pos_rest = src.rest_w[src_hips_name][0]
        delta = (hips_pos_anim - hips_pos_rest) * scale
        if not rm: delta = np.array([0.0, delta[1], 0.0])
        hips_local = np.array(target_skel[target_map['Hips']][1], float) + delta
        # floor correction
        lift = 0.0
        if not skip_floor and feet_rig:
            # world positions with current locals
            pos = {}
            for j in order:
                p = target_skel[j][0]
                if p is None: pp, pr = np.zeros(3), np.eye(3)
                else: pp, pr = pos[p]
                lt = hips_local if j == target_map['Hips'] else np.array(target_skel[j][1], float)
                R = q_to_mat(local[j])
                pos[j] = (pp + pr @ lt, pr @ R)
            min_y = min(pos[f][0][1] for f in feet_rig if f in pos)
            if min_y < 0:
                lift = -min_y; hips_local = hips_local + np.array([0.0, lift, 0.0])
                max_lift = max(max_lift, lift)
        for j in order: joint_quats[j].append(local[j])
        hips_trans.append(hips_local.tolist())
    return {'times': list(src.times), 'joint_quats': joint_quats,
            'hips_trans': hips_trans, 'max_floor_lift': max_lift,
            'hips_scale': scale, 'n_frames': n}

# ---------- glTF writing ----------
def box_geometry():
    # 24 verts, face normals, indices
    faces = [
        ((1, 0, 0), [(0.5, -0.5, 0.5), (0.5, -0.5, -0.5), (0.5, 0.5, -0.5), (0.5, 0.5, 0.5)]),
        ((-1, 0, 0), [(-0.5, -0.5, -0.5), (-0.5, -0.5, 0.5), (-0.5, 0.5, 0.5), (-0.5, 0.5, -0.5)]),
        ((0, 1, 0), [(-0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, -0.5), (-0.5, 0.5, -0.5)]),
        ((0, -1, 0), [(-0.5, -0.5, -0.5), (0.5, -0.5, -0.5), (0.5, -0.5, 0.5), (-0.5, -0.5, 0.5)]),
        ((0, 0, 1), [(-0.5, -0.5, 0.5), (0.5, -0.5, 0.5), (0.5, 0.5, 0.5), (-0.5, 0.5, 0.5)]),
        ((0, 0, -1), [(0.5, -0.5, -0.5), (-0.5, -0.5, -0.5), (-0.5, 0.5, -0.5), (0.5, 0.5, -0.5)]),
    ]
    pos, nor, idx = [], [], []
    for n, verts in faces:
        base = len(pos)
        for v in verts: pos.append(list(v)); nor.append(list(n))
        idx.extend([base, base+1, base+2, base, base+2, base+3])
    return pos, nor, idx
def sphere_geometry():
    import math as m
    lon, lat = 16, 10
    pos, nor, idx = [], [], []
    for i in range(lat+1):
        th = m.pi * i / lat
        for j in range(lon+1):
            ph = 2*m.pi * j / lon
            x = m.sin(th)*m.cos(ph); y = m.cos(th); z = m.sin(th)*m.sin(ph)
            pos.append([x, y, z]); nor.append([x, y, z])
    for i in range(lat):
        for j in range(lon):
            a = i*(lon+1)+j; b = a+1; c = a+lon+1; d = c+1
            idx.extend([a, c, b, b, c, d])
    return pos, nor, idx

class GLBWriter:
    def __init__(self):
        self.bin = bytearray(); self.bufferViews = []; self.accessors = []
    def add(self, data_bytes, target=None):
        while len(self.bin) % 4: self.bin.append(0)
        off = len(self.bin); self.bin.extend(data_bytes)
        self.bufferViews.append({'buffer': 0, 'byteOffset': off, 'byteLength': len(data_bytes),
                                 **({'target': target} if target else {})})
        return len(self.bufferViews)-1
    def add_floats(self, rows, ncomp, target=None):
        flat = [v for r in rows for v in r]
        data = struct.pack('<%df' % len(flat), *flat) if flat else b''
        bv = self.add(data, target)
        mn = [min(r[i] for r in rows) for i in range(ncomp)] if rows else [0]*ncomp
        mx = [max(r[i] for r in rows) for i in range(ncomp)] if rows else [0]*ncomp
        self.accessors.append({'bufferView': bv, 'componentType': 5126, 'count': len(rows),
                               'type': {1: 'SCALAR', 2: 'VEC2', 3: 'VEC3', 4: 'VEC4'}[ncomp],
                               'min': mn, 'max': mx})
        return len(self.accessors)-1
    def add_indices(self, idx):
        data = struct.pack('<%dH' % len(idx), *idx)
        bv = self.add(data, 34963)
        self.accessors.append({'bufferView': bv, 'componentType': 5123, 'count': len(idx), 'type': 'SCALAR'})
        return len(self.accessors)-1

import struct as _struct_mod
struct = _struct_mod

PROXY = [
    ('Hips', 'boxBody', [0, -0.03, 0], [0.36, 0.20, 0.24]),
    ('Neck', 'boxBody', [0, 0.07, 0], [0.12, 0.16, 0.12]),
    ('Chest', 'boxTorso', [0, -0.22, 0], [0.46, 0.58, 0.27]),
    ('Head', 'sphere', [0, 0.10, 0.01], [0.17, 0.19, 0.18]),
    ('LeftArm', 'boxBody', [0, -0.15, 0], [0.10, 0.30, 0.10]),
    ('RightArm', 'boxBody', [0, -0.15, 0], [0.10, 0.30, 0.10]),
    ('LeftForeArm', 'boxBody', [0, -0.14, 0], [0.09, 0.28, 0.09]),
    ('RightForeArm', 'boxBody', [0, -0.14, 0], [0.09, 0.28, 0.09]),
    ('LeftHand', 'boxBody', [0, -0.05, 0], [0.09, 0.13, 0.05]),
    ('RightHand', 'boxBody', [0, -0.05, 0], [0.09, 0.13, 0.05]),
    ('LeftUpLeg', 'boxBody', [0, -0.22, 0], [0.14, 0.44, 0.14]),
    ('RightUpLeg', 'boxBody', [0, -0.22, 0], [0.14, 0.44, 0.14]),
    ('LeftLeg', 'boxBody', [0, -0.21, 0], [0.11, 0.42, 0.11]),
    ('RightLeg', 'boxBody', [0, -0.21, 0], [0.11, 0.42, 0.11]),
    ('LeftFoot', 'boxBody', [0, -0.03, 0.04], [0.11, 0.07, 0.26]),
    ('RightFoot', 'boxBody', [0, -0.03, 0.04], [0.11, 0.07, 0.26]),
]

def write_glb(path, target_skel, root_name, anim_name, times, joint_quats,
              hips_trans, hips_joint, animated_joints, with_proxy):
    w = GLBWriter()
    order = topo_order(target_skel)
    nodes = []
    index_of = {}
    for j in order:
        p, tr, q = target_skel[j]
        node = {'name': j}
        if tr != [0, 0, 0]: node['translation'] = tr
        if q != IDENT_Q: node['rotation'] = q
        index_of[j] = len(nodes); nodes.append(node)
    for j in order:
        p = target_skel[j][0]
        if p is not None: nodes[index_of[p]].setdefault('children', []).append(index_of[j])
    mesh_defs = []
    if with_proxy:
        bp, bn, bi = box_geometry(); sp, sn, si = sphere_geometry()
        pos_acc = w.add_floats(bp, 3, 34962); nor_acc = w.add_floats(bn, 3, 34962)
        idx_acc = w.add_indices(bi)
        spos_acc = w.add_floats(sp, 3, 34962); snor_acc = w.add_floats(sn, 3, 34962)
        sidx_acc = w.add_indices(si)
        mesh_defs = [
            {'name': 'boxBody', 'primitives': [{'attributes': {'POSITION': pos_acc, 'NORMAL': nor_acc}, 'indices': idx_acc, 'material': 0}]},
            {'name': 'boxTorso', 'primitives': [{'attributes': {'POSITION': pos_acc, 'NORMAL': nor_acc}, 'indices': idx_acc, 'material': 1}]},
            {'name': 'sphere', 'primitives': [{'attributes': {'POSITION': spos_acc, 'NORMAL': snor_acc}, 'indices': sidx_acc, 'material': 2}]},
        ]
        mesh_idx = {'boxBody': 0, 'boxTorso': 1, 'sphere': 2}
        for joint, mesh, tr, sc in PROXY:
            if joint not in index_of: continue
            pn = {'name': f'proxy-{joint}', 'mesh': mesh_idx[mesh], 'translation': tr, 'scale': sc}
            nodes.append(pn)
            nodes[index_of[joint]].setdefault('children', []).append(len(nodes)-1)
    materials = [
        {'name': 'proxyBody', 'pbrMetallicRoughness': {'baseColorFactor': [0.62, 0.66, 0.72, 1.0], 'metallicFactor': 0.0, 'roughnessFactor': 0.9}},
        {'name': 'proxyTorso', 'pbrMetallicRoughness': {'baseColorFactor': [0.25, 0.32, 0.45, 1.0], 'metallicFactor': 0.0, 'roughnessFactor': 0.9}},
        {'name': 'proxyHead', 'pbrMetallicRoughness': {'baseColorFactor': [0.85, 0.70, 0.55, 1.0], 'metallicFactor': 0.0, 'roughnessFactor': 0.9}},
    ] if with_proxy else []
    # animation
    times_acc = w.add_floats([[t] for t in times], 1)
    channels, samplers = [], []
    for j in animated_joints:
        if j not in index_of: continue
        rot_acc = w.add_floats(joint_quats[j], 4)
        samplers.append({'input': times_acc, 'output': rot_acc})
        channels.append({'sampler': len(samplers)-1, 'target': {'node': index_of[j], 'path': 'rotation'}})
    tr_acc = w.add_floats(hips_trans, 3)
    samplers.append({'input': times_acc, 'output': tr_acc})
    channels.append({'sampler': len(samplers)-1, 'target': {'node': index_of[hips_joint], 'path': 'translation'}})
    doc = {'asset': {'version': '2.0', 'generator': 'mochiichao-retarget-pass-1'},
           'scene': 0, 'scenes': [{'nodes': [index_of[root_name]]}],
           'nodes': nodes,
           'animations': [{'name': anim_name, 'samplers': samplers, 'channels': channels}],
           'buffers': [{'byteLength': len(w.bin)}],
           'bufferViews': w.bufferViews, 'accessors': w.accessors}
    if mesh_defs: doc['meshes'] = mesh_defs
    if materials: doc['materials'] = materials
    js = json.dumps(doc, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    total = 12 + 8 + len(js) + 8 + len(w.bin)
    while len(w.bin) % 4: w.bin.append(0)
    total = 12 + 8 + len(js) + 8 + len(w.bin)
    out = bytearray()
    out += struct.pack('<III', 0x46546C67, 2, total)
    out += struct.pack('<II', len(js), 0x4E4F534A) + js
    out += struct.pack('<II', len(w.bin), 0x004E4942) + w.bin
    open(path, 'wb').write(bytes(out))
    return os.path.getsize(path)

# ---------- main ----------
def main():
    os.makedirs(OUT, exist_ok=True)
    human_skel = human_skeleton()
    doro_skel, doro_root = rig_skeleton_from_glb(os.path.expanduser('~/workspace/mochiichao-work/sprites-bake/rigged/dorowani/dorowani-rigged.glb'))
    gabu_skel, gabu_root = rig_skeleton_from_glb(os.path.expanduser('~/workspace/mochiichao-work/sprites-bake/rigged/gabu/gabu_rigged.glb'))
    targets = {
        'human-canonical22': (human_skel, 'Root', {s: s for s in human_skel if s != 'Root'}, {}, SEG_CHILD_HUMAN),
        'dorowani-v1': (doro_skel, doro_root, DORO_MAP, {'Tail': 0.20, 'Tail1': 0.14, 'Tail2': 0.08}, SEG_CHILD_DORO),
        'gabu-v1': (gabu_skel, gabu_root, GABU_MAP, {'Tail': 0.20, 'TailMid': 0.14, 'TailTip': 0.08}, SEG_CHILD_HUMAN),
    }
    cache_dir = os.path.join(OUT, '_cache')
    jobs = {j['cache']: j for j in json.load(open(os.path.join(cache_dir, 'sample_jobs.json')))}
    cache_data = {}
    def get_cache(name):
        if name not in cache_data:
            p = os.path.join(cache_dir, name)
            cache_data[name] = json.load(open(p)) if os.path.exists(p) else None
        return cache_data[name]
    rows = []; render_list = []; warnings = []
    only = None
    if '--only' in sys.argv:
        only = set(sys.argv[sys.argv.index('--only')+1].split(','))
    for c in CLIPS:
        if only is not None and c['id'] not in only: continue
        cid, action = c['id'], c['action']
        s, e, pv = parse_frames(c)
        fmt = c['format']
        # source provider + map
        if fmt == 'glTF':
            src = GLBSource(os.path.join(W, c['staged_path']), c['clip_name'])
            smap, hips_name = QUAT_MAP, 'DEF-hips'
            amap = QUAT_AIM
            fps_out, frames_desc = round(src.fps), f"full animation {c['clip_name']}, {len(src.times)} keys at {src.fps:.1f} fps (manifest nominal {c.get('frames')})"
            def proof_idx(src=src, pv=pv):
                if pv is None: return len(src.times)//2
                t = pv/24.0
                return min(range(len(src.times)), key=lambda i: abs(src.times[i]-t))
        elif fmt == 'GLB':
            src = GLBSource(os.path.join(W, c['staged_path']), c['clip_name'])
            smap, hips_name = UAL_MAP, 'mixamorig:Hips'
            amap = UAL_AIM
            fps_out, frames_desc = round(src.fps), f"full animation {c['clip_name']}, {len(src.times)} keys at {src.fps:.1f} fps (manifest nominal {c.get('frames')})"
            def proof_idx(src=src, pv=pv):
                if pv is None: return len(src.times)//2
                t = pv/24.0
                return min(range(len(src.times)), key=lambda i: abs(src.times[i]-t))
        elif fmt == 'BVH':
            job = jobs[f"bvh-{os.path.basename(c['staged_path'])}.json"]
            cd = get_cache(job['cache'])
            if cd is None: warnings.append(f"{cid}: BVH cache missing, skipped"); continue
            cjob = [x for x in job['clips'] if x['id'] == cid][0]
            src = CacheSource(cd, cjob)
            smap, hips_name = CMU_MAP, 'Hips'
            amap = CMU_AIM
            fps_out, frames_desc = cjob['fps'], f"frames {cjob['start']}-{cjob['end']} step {cjob['step']} -> {len(src.times)} keys at {cjob['fps']} fps" + (" (guard TRIM 3176-3296 only)" if cid == 'cmu-guard-13-17' else "")
            def proof_idx(src=src, pv=pv, cjob=cjob):
                if pv is None: return len(src.times)//2
                return max(0, min(len(src.times)-1, (pv-cjob['start'])//cjob['step']))
        elif fmt == 'FBX':
            job = jobs[f"fbx-{os.path.basename(c['staged_path'])}.json"]
            cd = get_cache(job['cache'])
            if cd is None: warnings.append(f"{cid}: FBX cache missing, skipped"); continue
            cjob = [x for x in job['clips'] if x['id'] == cid][0]
            # resolved range from cache
            rs, re_ = cjob['start'], cjob['end']
            if rs is None:
                rs, re_ = cd['clips'][[x['id'] for x in cd['clips']].index(cid)]['start'], cd['clips'][[x['id'] for x in cd['clips']].index(cid)]['end']
            cjob2 = dict(cjob, start=rs, end=re_)
            src = CacheSource(cd, cjob2)
            smap, hips_name = FBX_MAP, 'hip'
            amap = FBX_AIM
            fps_out, frames_desc = 30, f"frames {rs}-{re_} at 30 fps ({len(src.times)} keys)" + (" (manifest frames None: full take from FBX action range)" if s is None else "")
            def proof_idx(src=src, pv=pv, cjob=cjob2):
                if pv is None: return len(src.times)//2
                return max(0, min(len(src.times)-1, pv-cjob['start']))
        else:
            warnings.append(f"{cid}: unknown format {fmt}"); continue
        pi = proof_idx()
        proof_time = src.times[pi]
        is_rm = (c.get('clip_name') or '').endswith('_RM')
        rig_list = ['human-canonical22']
        if action in CREATURE_ACTIONS: rig_list += ['dorowani-v1', 'gabu-v1']
        row = {'id': cid, 'action': action, 'family': fmt, 'source_clip': c.get('clip_name'),
               'frames_used': frames_desc, 'fps_out': fps_out, 'proof_time': proof_time,
               'rigs': {}}
        for rig in rig_list:
            tskel, troot, tmap, tails, seg = targets[rig]
            res = retarget_clip(src, smap, hips_name, tskel, tmap, tails, None,
                                rm=False, skip_floor=(action in SKIP_FLOOR),
                                aim_map=amap, seg_child=seg)
            animated = sorted(set(tmap.values()) | set(tails.keys()) |
                              ({'Spine1'} if 'Spine1' in tskel and 'Spine1' not in tmap.values() else set()))
            fname = f"{action}-{cid}.glb"
            fpath = os.path.join(OUT, rig, fname)
            size = write_glb(fpath, tskel, troot, f"{action}-{cid}", res['times'],
                             res['joint_quats'], res['hips_trans'], tmap['Hips'],
                             animated, with_proxy=(rig == 'human-canonical22'))
            entry = {'file': f"retargeted/{rig}/{fname}", 'bytes': size,
                     'rig_version': 'v1 (v2-fixed empty at run; re-retarget owed)' if rig != 'human-canonical22' else 'WH-Canonical-22 procedural',
                     'root_motion': 'in-place (hips X/Z stripped, Y kept)',
                     'max_floor_lift_m': round(res['max_floor_lift'], 4),
                     'eye_check': 'pending-review'}
            row['rigs'][rig] = entry
            # creatures get front+side always: front view foreshortens the
            # Z stride on skeleton proxies, side view proves stride/floor.
            if rig != 'human-canonical22':
                cams = ['front', 'side']
            else:
                cams = ['front', 'side'] if (action.startswith('attack') or action.startswith('guard') or action in ('shield-dash', 'shield-break')) else ['front']
            render_list.append({'glb': fpath, 'rig': rig, 'clip_id': cid, 'action': action,
                                'proof_time': proof_time, 'cameras': cams,
                                'png_base': f"retargeted/previews/{rig}-{action}-{cid}"})
            if is_rm:
                res2 = retarget_clip(src, smap, hips_name, tskel, tmap, tails, None,
                                     rm=True, skip_floor=(action in SKIP_FLOOR),
                                     aim_map=amap, seg_child=seg)
                fname2 = f"{action}-{cid}-rm.glb"
                fpath2 = os.path.join(OUT, rig, fname2)
                size2 = write_glb(fpath2, tskel, troot, f"{action}-{cid}-rm", res2['times'],
                                  res2['joint_quats'], res2['hips_trans'], tmap['Hips'],
                                  animated, with_proxy=(rig == 'human-canonical22'))
                row['rigs'][rig]['rm_variant'] = {'file': f"retargeted/{rig}/{fname2}", 'bytes': size2,
                                                  'root_motion': 'RM variant: full root translation kept (separately flagged, never the default)',
                                                  'eye_check': 'pending-review'}
                render_list.append({'glb': fpath2, 'rig': rig, 'clip_id': cid+'-rm', 'action': action,
                                    'proof_time': proof_time, 'cameras': cams,
                                    'png_base': f"retargeted/previews/{rig}-{action}-{cid}-rm"})
        if rig_list == ['human-canonical22']:
            row['creature_note'] = 'human-only (human-specific motion; not forced onto creatures)'
        rows.append(row)
        print(f"BUILT {cid} rigs={rig_list} frames={len(src.times)} proof_t={proof_time:.2f}", flush=True)
    out_manifest = dict(MANIFEST)
    out_manifest['retarget'] = {
        'method': 'Aim retarget v2 (see build_retarget.py): chain joints (Spine, Chest, Neck, Head, Arm, ForeArm, UpLeg, Leg, Foot) take their world orientation from the source segment direction (child joint world pos minus joint world pos) with twist from the source joint world X axis, so segment directions transfer exactly for every family regardless of rest pose. World-delta (target desired = source world delta x target rest) is used only for Hips/Shoulders/Hands/ToeBase, whose own small boxes depend on it (aim-built children compensate in locals). Pure world-delta was REJECTED by pilot proof: source arms rest sideways (T-pose) while the canonical rest hangs down, so the delta double-applied the rest difference and walk arms stuck out sideways. Local-copy was rejected earlier: source rests carry -90deg X root conversion + non-identity hips rest, local copy would pitch torsos ~104deg.',
        'rulings': {
            'spine': 'First spine segment -> Spine slot; Chest slot follows the TERMINAL spine segment (terminal spine joint -> neck), so intermediate spine motion is folded into Chest. Quat spine.001->spine.002 drives Spine, spine.003->neck drives Chest. CMU LowerBack->Spine drives Spine, Spine2->Neck drives Chest (Spine/Spine1 folded). UAL Spine->Spine1 drives Spine, Spine2->Neck drives Chest. FBX abdomen->chest drives Spine, chest->neck drives Chest. Dorowani Spine1 follows Spine desired world; Dorowani Chest slot = Spine2 (Spine2->Neck segment).',
            'bind_pose': 'Canonical file: identity rest rotations, retarget by name, no rest correction — implemented as world-delta, which reduces to name mapping when rests match and corrects when they do not (Gabu/Dorowani non-identity rests). Verified on one clip per family before batching (see verification notes in retarget_notes_decisions.md).',
            'root_motion': 'Default in-place: hips X/Z delta stripped, Y kept. RM twins (Roll_RM, Sword_Attack_RM) get extra *-rm.glb with full translation; default stays in-place.',
            'fingers_toes': 'Finger chains, eyes, hip helpers (LHipJoint/RHipJoint, Buttock) dropped (WH-22 has none; creature fingers hold rest, no source channels). ToeBase kept where source has it; FBX clips copy Foot rotation to ToeBase (no toe bone in source).',
            'trims': 'Guard = 13_17 frames 3176-3296 only. Mixed/punch sequences use manifest frame ranges (full file where manifest says so). Sit takes retargeted at full manifest range with hold-trim notes recorded; cj-sit-couch hold ~71-150, proof at frame 106.',
            'creature': '68 creature-eligible clips also onto Dorowani-v1 + Gabu-v1. Tail: no source tail channels — tail joints get gentle sway from Chest world delta (0.20/0.14/0.08 down the chain), never frozen. Legs: hips delta scaled by target/source rest-hips-height ratio + per-frame floor lift so feet never go below y=0.',
            'rig_versions': 'v2-fixed dirs EMPTY at run (fix pass still working) -> v1 rigs used; re-retarget onto fixed rigs owed. Human target is procedural WH-Canonical-22 (canonical_skeleton.json).',
            'creature_proof_limit': 'Creature GLBs are skeleton+animation (no mesh): the rigged meshes are ~117 MB each, so per-clip full-mesh copies are impractical. Creature proof renders are skeleton-proxy renders of the exported GLB (same action); skinned-mesh shell-drag verification is NOT claimed from proxy renders and belongs to the rig-fix lane that owns the meshes.',
        },
        'rows': rows, 'warnings': warnings,
    }
    json.dump(out_manifest, open(os.path.join(BASE, 'retarget-manifest.json'), 'w'), indent=1)
    json.dump(render_list, open(os.path.join(OUT, 'render_list.json'), 'w'), indent=1)
    print(f"DONE rows={len(rows)} warnings={warnings} renders={len(render_list)}")

if __name__ == '__main__':
    main()
