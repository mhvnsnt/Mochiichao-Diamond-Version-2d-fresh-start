#!/usr/bin/env python3
"""Pure-Python BVH forward kinematics + frame-hunt metrics (no Blender).
Usage: analyze_bvh.py <bvh> [mode]  modes: kick | guard | summary
kick: per-frame leg extension ratio, foot height above take-min, forward
  reach; prints top apex candidates per leg and per 100-frame window max.
guard: per 120-frame window: mean joint speed, hand-height vs head,
  feet spread; prints lowest-motion windows with hands up.
summary: per 100-frame window means for hand height, hip height, speed.
BVH channel order is read from the file (usually Zrotation Xrotation
Yrotation for CMU); rotations applied in that order, X/Y/Z in cm->m /100
is NOT applied (offsets in cm, kept consistent; ratios are unit-free).
"""
import sys, math, re
import numpy as np

def parse_bvh(path):
    with open(path, errors="ignore") as f:
        lines = f.read().splitlines()
    # hierarchy parse: token stream
    toks = []
    for ln in lines:
        toks += ln.replace("{", " { ").replace("}", " } ").split()
    i = 0
    nodes = []  # dicts: name, parent, offset, channels(list), order
    stack = []
    # simple recursive descent over token list
    def parse_node(idx, parent):
        # toks[idx] is ROOT or JOINT, next is name
        kind = toks[idx]; name = toks[idx + 1]
        assert toks[idx + 2] == "{"
        j = idx + 3
        offset = None; channels = []
        children = []
        while toks[j] != "}":
            if toks[j] == "OFFSET":
                offset = [float(x) for x in toks[j+1:j+4]]; j += 4
            elif toks[j] == "CHANNELS":
                n = int(toks[j+1]); channels = toks[j+2:j+2+n]; j += 2 + n
            elif toks[j] in ("JOINT", "ROOT"):
                child, j = parse_node(j, len(nodes))
                children.append(child)
            elif toks[j] == "End":
                # End Site { OFFSET ... }
                assert toks[j+1] == "Site"
                k = j + 2
                assert toks[k] == "{"
                off = [float(x) for x in toks[k+2:k+5]]
                # find closing }
                k2 = k
                while toks[k2] != "}":
                    k2 += 1
                nodes.append({"name": name + "_End", "parent": len(nodes),
                              "offset": off, "channels": [], "children": []})
                # fix: parent index must be this node; handled below
                j = k2 + 1
            else:
                j += 1
        node = {"name": name, "parent": parent, "offset": offset,
                "channels": channels, "children": children}
        nodes.append(node)
        return len(nodes) - 1, j + 1
    # find HIERARCHY ROOT
    ri = toks.index("ROOT")
    root_idx, _ = parse_node(ri, -1)
    # NOTE: children indices recorded before parent appended can be off
    # for End sites; rebuild parent links from a second clean parse below.
    # --- second pass: flat ordered list with explicit parent stack ---
    nodes2 = []
    stack = []  # (node_idx, depth-brace count) simplified: use recursion on lines
    # Use line-based recursive parser instead (robust for CMU files)
    lines2 = [ln.strip() for ln in lines]
    pos = [0]
    def parse_lines(parent):
        # expects current line "ROOT name" or "JOINT name"
        ln = lines2[pos[0]]; pos[0] += 1
        parts = ln.split()
        name = parts[1]
        assert lines2[pos[0]] == "{", lines2[pos[0]]; pos[0] += 1
        idx = len(nodes2)
        node = {"name": name, "parent": parent, "offset": None,
                "channels": [], "children": []}
        nodes2.append(node)
        while True:
            ln = lines2[pos[0]]; pos[0] += 1
            if ln == "}":
                break
            if ln.startswith("OFFSET"):
                node["offset"] = [float(x) for x in ln.split()[1:4]]
            elif ln.startswith("CHANNELS"):
                p = ln.split(); node["channels"] = p[2:]
            elif ln.startswith(("JOINT", "ROOT")):
                pos[0] -= 1
                c = parse_lines(idx)
                node["children"].append(c)
            elif ln.startswith("End"):
                # End Site { OFFSET ... }
                assert lines2[pos[0]] == "{"; pos[0] += 1
                off = [float(x) for x in lines2[pos[0]].split()[1:4]]; pos[0] += 1
                assert lines2[pos[0]] == "}"; pos[0] += 1
                ei = len(nodes2)
                nodes2.append({"name": name + "_End", "parent": idx,
                               "offset": off, "channels": [], "children": []})
                node["children"].append(ei)
        return idx
    # skip to MOTION marker for frame data; hierarchy ends before it
    mi = next(k for k, ln in enumerate(lines2) if ln == "MOTION")
    # parse_lines must stop at MOTION: temporarily truncate
    saved = lines2[mi:]
    lines2 = lines2[:mi]
    pos[0] = 1  # skip "HIERARCHY"
    parse_lines(-1)
    lines2 = saved
    # motion data
    frames = None; ftime = None; data = []
    for ln in lines:
        if ln.strip().startswith("Frames:"):
            frames = int(ln.split(":")[1])
        elif ln.strip().startswith("Frame Time:"):
            ftime = float(ln.split(":")[1])
        elif ln.strip() and ln.strip()[0] in "-0123456789." and frames is not None:
            vals = [float(x) for x in ln.split()]
            if len(vals) > 10:
                data.append(vals)
    data = np.array(data[:frames])
    # channel layout
    layout = []  # (node_idx, channel_name)
    for ni, n in enumerate(nodes2):
        for ch in n["channels"]:
            layout.append((ni, ch))
    assert data.shape[1] == len(layout), (data.shape, len(layout))
    return nodes2, data, ftime

def rot_matrix(axis, deg):
    a = math.radians(deg); c = math.cos(a); s = math.sin(a)
    if axis == "Xrotation":
        return np.array([[1,0,0],[0,c,-s],[0,s,c]])
    if axis == "Yrotation":
        return np.array([[c,0,s],[0,1,0],[-s,0,c]])
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])

def fk(nodes, data, fi):
    # channel pointer
    ptr = 0; vals = {}
    for ni, n in enumerate(nodes):
        for ch in n["channels"]:
            vals[(ni, ch)] = data[fi, ptr]; ptr += 1
    pos = {}; rot = {}
    for ni, n in enumerate(nodes):
        off = np.array(n["offset"], float)
        R = np.eye(3)
        for ch in n["channels"]:
            if "rotation" in ch:
                R = R @ rot_matrix(ch, vals[(ni, ch)])
        if n["parent"] is None or n["parent"] < 0:
            p = np.zeros(3)
            for ch in ("Xposition", "Yposition", "Zposition"):
                if (ni, ch) in vals:
                    p[{"Xposition":0,"Yposition":1,"Zposition":2}[ch]] = vals[(ni, ch)]
            pos[ni] = p; rot[ni] = R
        else:
            pp, pr = pos[n["parent"]], rot[n["parent"]]
            pos[ni] = pp + pr @ off
            rot[ni] = pr @ R
    return {nodes[i]["name"]: pos[i] for i in range(len(nodes))}

def main():
    path, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "summary")
    nodes, data, ftime = parse_bvh(path)
    byname = {n["name"]: i for i, n in enumerate(nodes)}
    print(f"frames={len(data)} dt={ftime} joints={len(nodes)}")
    # precompute positions for key joints only, every frame (31 joints is cheap)
    keys = ["Hips","Head","LeftUpLeg","LeftLeg","LeftFoot","LeftToeBase",
            "RightUpLeg","RightLeg","RightFoot","RightToeBase",
            "LeftHand","RightHand","LeftForeArm","RightForeArm"]
    P = {k: [] for k in keys}
    for fi in range(len(data)):
        p = fk(nodes, data, fi)
        for k in keys:
            P[k].append(p[k])
    P = {k: np.array(v) for k, v in P.items()}
    ground = min(P["LeftFoot"][:,1].min(), P["RightFoot"][:,1].min())
    def leg_metrics(side):
        hip, knee, ank = P[side+"UpLeg"], P[side+"Leg"], P[side+"Foot"]
        thigh = np.linalg.norm(knee - hip, axis=1)
        shin = np.linalg.norm(ank - knee, axis=1)
        dist = np.linalg.norm(ank - hip, axis=1)
        ext = dist / np.maximum(thigh + shin, 1e-6)
        # knee angle: 180 = straight
        v1 = hip - knee; v2 = ank - knee
        cosang = np.sum(v1*v2, axis=1) / np.maximum(np.linalg.norm(v1,axis=1)*np.linalg.norm(v2,axis=1), 1e-6)
        knee_ang = np.degrees(np.arccos(np.clip(cosang, -1, 1)))
        fh = P[side+"Foot"][:,1] - ground
        # forward reach: horizontal distance foot from hips
        reach = np.linalg.norm(P[side+"Foot"][:,[0,2]] - P["Hips"][:,[0,2]], axis=1)
        return ext, knee_ang, fh, reach
    if mode == "kick":
        for side in ("Left", "Right"):
            ext, ka, fh, reach = leg_metrics(side)
            # apex score: extension dominates, foot must be off ground & forward
            score = ext * 2.0 + np.minimum(fh/60.0, 1.0) * 0.5 + np.minimum(reach/80.0, 1.0) * 0.5
            order = np.argsort(score)[::-1]
            print(f"--- {side} leg: top apex candidates (score, frame, ext, kneeAng, footH, reach) ---")
            shown = []
            for fi in order:
                if all(abs(int(fi)-s) > 60 for s in shown):
                    shown.append(int(fi))
                    print(f"  frame {fi} score={score[fi]:.3f} ext={ext[fi]:.3f} knee={ka[fi]:.0f} footH={fh[fi]:.1f} reach={reach[fi]:.1f}")
                if len(shown) >= 8:
                    break
            # also max foot height frames (for contrast: chamber check)
            order2 = np.argsort(fh)[::-1]
            print(f"  max-foot-height frames: {[(int(f), round(float(fh[f]),1), round(float(ext[f]),3)) for f in order2[:5]]}")
    elif mode == "guard":
        speed = np.zeros(len(data))
        for k in keys:
            d = np.diff(P[k], axis=0)
            speed[1:] += np.linalg.norm(d, axis=1)
        speed /= len(keys)
        # smooth over 30 frames
        sm = np.convolve(speed, np.ones(30)/30, mode="same")
        hand_h = (P["LeftHand"][:,1] + P["RightHand"][:,1])/2 - P["Head"][:,1]
        print("--- 120-frame windows: meanSpeed, meanHandMinusHead, meanHipH ---")
        for s in range(0, len(data)-120, 120):
            print(f"  {s}-{s+120} speed={sm[s:s+120].mean():.2f} hand-head={hand_h[s:s+120].mean():.1f} hipH={P['Hips'][s:s+120,1].mean():.1f}")
        print("--- lowest-motion 120-frame windows with hands near/above head level ---")
        cand = []
        for s in range(0, len(data)-120):
            cand.append((sm[s:s+120].mean(), s, hand_h[s:s+120].mean()))
        cand.sort()
        for sp, s, hh in cand[:12]:
            print(f"  start {s} speed={sp:.2f} hand-head={hh:.1f}")
        print("--- highest hand-height sustained windows ---")
        cand2 = sorted(((hand_h[s:s+120].mean(), s, sm[s:s+120].mean()) for s in range(0, len(data)-120)), reverse=True)
        for hh, s, sp in cand2[:12]:
            print(f"  start {s} hand-head={hh:.1f} speed={sp:.2f}")
    else:
        speed = np.zeros(len(data))
        for k in ["Hips","Head","LeftHand","RightHand","LeftFoot","RightFoot"]:
            d = np.diff(P[k], axis=0)
            speed[1:] += np.linalg.norm(d, axis=1)
        speed /= 6
        hand_h = (P["LeftHand"][:,1] + P["RightHand"][:,1])/2 - P["Head"][:,1]
        print("--- 100-frame windows: speed, hand-head, hipH, footH L/R ---")
        for s in range(0, len(data), 100):
            e = min(s+100, len(data))
            print(f"  {s}-{e} speed={speed[s:e].mean():.2f} hand-head={hand_h[s:e].mean():.1f} hipH={P['Hips'][s:e,1].mean():.1f} footHL={P['LeftFoot'][s:e,1].mean()-ground:.1f} footHR={P['RightFoot'][s:e,1].mean()-ground:.1f}")

if __name__ == "__main__":
    main()
