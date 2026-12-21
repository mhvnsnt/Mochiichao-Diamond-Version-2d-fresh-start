#!/usr/bin/env python3
"""Batch 9 (Pistol_Shoot re-derivation, fresh): parse the staged Quaternius
Godot glTF mirror and report sampler-level facts for Pistol_Shoot vs
Pistol_Aim_Neutral. Pure Python + numpy; reads the .bin buffer directly.
No Blender. Output is facts only; wiring decisions are made by the caller.
Usage: python3 b9_gltf_probe.py [gltf_path]
"""
import json, struct, sys
import numpy as np

GLTF = sys.argv[1] if len(sys.argv) > 1 else \
    "staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf"
BIN = GLTF.rsplit("/", 1)[0] + "/AnimationLibrary_Godot_Standard.bin"

g = json.load(open(GLTF))
buf = open(BIN, "rb").read()
print("animations:", len(g.get("animations", [])))
print("names:", sorted(a["name"] for a in g["animations"]))

CT = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 1), 5123: ("H", 1),
      5125: ("I", 1), 5126: ("f", 1)}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}

def read_accessor(idx):
    a = g["accessors"][idx]
    bv = g["bufferViews"][a["bufferView"]]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    fmt, _ = CT[a["componentType"]]
    n = NC[a["type"]]
    stride = bv.get("byteStride") or n * struct.calcsize(fmt)
    out = []
    for i in range(a["count"]):
        vals = struct.unpack_from("<" + fmt * n, buf, off + i * stride)
        out.append(vals)
    return np.array(out, dtype=np.float64)

def anim_by_name(name):
    for a in g["animations"]:
        if a["name"] == name:
            return a
    return None

def quat_angle_deg(q1, q2):
    q1 = q1 / np.linalg.norm(q1)
    q2 = q2 / np.linalg.norm(q2)
    d = abs(float(np.dot(q1, q2)))
    d = min(1.0, d)
    return float(np.degrees(2 * np.arccos(d)))

def summarize(name):
    a = anim_by_name(name)
    if a is None:
        print(f"{name}: NOT PRESENT")
        return None
    print(f"\n=== {name} ===")
    print("channels:", len(a["channels"]), "samplers:", len(a["samplers"]))
    tmin, tmax = None, None
    chans = []
    for ch in a["channels"]:
        s = a["samplers"][ch["sampler"]]
        times = read_accessor(s["input"]).flatten()
        vals = read_accessor(s["output"])
        node = ch["target"]["node"]
        path = ch["target"]["path"]
        tmin = times.min() if tmin is None else min(tmin, times.min())
        tmax = times.max() if tmax is None else max(tmax, times.max())
        chans.append((node, path, times, vals))
        print(f"  node {node} {path}: {len(times)} keys t={times.min():.4f}..{times.max():.4f}")
    print(f"  time range: {tmin:.4f}..{tmax:.4f}  total keys: {sum(len(c[2]) for c in chans)}")
    return chans

ps = summarize("Pistol_Shoot")
an = summarize("Pistol_Aim_Neutral")
summarize("Pistol_Reload")

if ps and an:
    # Compare Pistol_Shoot vs Aim_Neutral per node+path at shared sample times.
    an_map = {(n, p): (t, v) for (n, p, t, v) in an}
    print("\n=== Pistol_Shoot vs Pistol_Aim_Neutral (per node/path) ===")
    worst = (0.0, None)
    for (node, path, times, vals) in ps:
        key = (node, path)
        if key not in an_map:
            print(f"  node {node} {path}: NO Aim_Neutral channel (shoot-only)")
            continue
        at, av = an_map[key]
        # sample Aim_Neutral at shoot times (nearest / hold)
        diffs = []
        for i, t in enumerate(times):
            j = int(np.argmin(np.abs(at - t)))
            if path == "rotation":
                diffs.append(quat_angle_deg(vals[i], av[j]))
            else:
                diffs.append(float(np.linalg.norm(vals[i] - av[j])))
        d = np.array(diffs)
        print(f"  node {node} {path}: max diff {d.max():.4f} (deg if rotation, units if translation) "
              f"at t={times[int(np.argmax(d))]:.4f}; mean {d.mean():.4f}")
        if d.max() > worst[0]:
            worst = (float(d.max()), f"node {node} {path} t={times[int(np.argmax(d))]:.4f}")
    print("WORST:", worst)
