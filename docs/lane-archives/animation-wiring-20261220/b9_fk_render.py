#!/usr/bin/env python3
"""Batch 9: pure-Python FK stick render of a glTF animation at time t.
No Blender on this VM (batch-1073 precedent: verified-fk-stick-render).
Parses the staged Godot glTF + .bin, samples the named animation, walks the
node hierarchy to joint world positions, draws front + side stick figures
with matplotlib. Usage:
  python3 b9_fk_render.py <gltf> <animation> <time> <outfile.png> [title]
"""
import json, struct, sys
import numpy as np

GLTF, ANIM, T, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
TITLE = sys.argv[5] if len(sys.argv) > 5 else f"{ANIM} t={T}"
BIN = GLTF.rsplit("/", 1)[0] + "/AnimationLibrary_Godot_Standard.bin"

g = json.load(open(GLTF))
buf = open(BIN, "rb").read()
CT = {5120: ("b", 1), 5121: ("B", 1), 5122: ("h", 1), 5123: ("H", 1),
      5125: ("I", 1), 5126: ("f", 1)}
NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}

def acc(idx):
    a = g["accessors"][idx]
    bv = g["bufferViews"][a["bufferView"]]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    fmt, _ = CT[a["componentType"]]
    n = NC[a["type"]]
    stride = bv.get("byteStride") or n * struct.calcsize(fmt)
    return np.array([struct.unpack_from("<" + fmt * n, buf, off + i * stride)
                     for i in range(a["count"])], dtype=np.float64)

nodes = g["nodes"]
parent = {}
for i, n in enumerate(nodes):
    for c in n.get("children", []):
        parent[c] = i

def slerp(q0, q1, u):
    q0 = q0 / np.linalg.norm(q0)
    q1 = q1 / np.linalg.norm(q1)
    d = float(np.dot(q0, q1))
    if d < 0:
        q1 = -q1
        d = -d
    if d > 0.9995:
        q = q0 + u * (q1 - q0)
        return q / np.linalg.norm(q)
    th = np.arccos(min(1.0, d))
    s = np.sin(th)
    return (np.sin((1 - u) * th) / s) * q0 + (np.sin(u * th) / s) * q1

def sample(times, vals, t, interp, path):
    times = times.flatten()
    if t <= times[0]:
        return vals[0]
    if t >= times[-1]:
        return vals[-1]
    i = int(np.searchsorted(times, t) - 1)
    if interp == "STEP":
        return vals[i]
    u = (t - times[i]) / (times[i + 1] - times[i])
    if path == "rotation":
        return slerp(vals[i], vals[i + 1], u)
    return vals[i] * (1 - u) + vals[i + 1] * u

# Rest TRS per node.
trs = {}
for i, n in enumerate(nodes):
    trs[i] = {
        "translation": np.array(n.get("translation", [0, 0, 0]), dtype=float),
        "rotation": np.array(n.get("rotation", [0, 0, 0, 1]), dtype=float),
        "scale": np.array(n.get("scale", [1, 1, 1]), dtype=float),
    }

anim = next(a for a in g["animations"] if a["name"] == ANIM)
for ch in anim["channels"]:
    s = anim["samplers"][ch["sampler"]]
    times = acc(s["input"])
    vals = acc(s["output"])
    trs[ch["target"]["node"]][ch["target"]["path"]] = sample(
        times, vals, T, s.get("interpolation", "LINEAR"), ch["target"]["path"])

def quat_mat(q):
    x, y, z, w = q / np.linalg.norm(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])

def local_mat(i):
    t, r, s = trs[i]["translation"], trs[i]["rotation"], trs[i]["scale"]
    M = np.eye(4)
    M[:3, :3] = quat_mat(r) * s[None, :]
    M[:3, 3] = t
    return M

world = {}
def compute(i, parent_mat):
    M = parent_mat @ local_mat(i)
    world[i] = M
    for c in nodes[i].get("children", []):
        compute(c, M)

for i in range(len(nodes)):
    if i not in parent:
        compute(i, np.eye(4))

joints = g["skins"][0]["joints"]
pos = {j: world[j][:3, 3] for j in joints}

# Main chain for drawing (skip finger sub-chains for readability).
MAIN = {"DEF-hips", "DEF-spine.001", "DEF-spine.002", "DEF-spine.003",
        "DEF-neck", "DEF-head", "DEF-shoulder.L", "DEF-shoulder.R",
        "DEF-upper_arm.L", "DEF-forearm.L", "DEF-hand.L",
        "DEF-upper_arm.R", "DEF-forearm.R", "DEF-hand.R",
        "DEF-thigh.L", "DEF-shin.L", "DEF-foot.L", "DEF-toe.L",
        "DEF-thigh.R", "DEF-shin.R", "DEF-foot.R", "DEF-toe.R"}
name = {j: nodes[j].get("name", str(j)) for j in joints}
main_joints = [j for j in joints if name[j] in MAIN]

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(10, 6))
fig.suptitle(TITLE, fontsize=12)
for ax, (a, b, ttl) in zip(axes, [(0, 1, "front (X-Y)"), (2, 1, "side (Z-Y)")]):
    for j in main_joints:
        p = pos[j]
        pj = parent.get(j)
        if pj is not None and pj in pos and name[pj] in MAIN:
            q = pos[pj]
            ax.plot([p[a], q[a]], [p[b], q[b]], color="#3366cc", lw=2.5,
                    solid_capstyle="round")
    for j in main_joints:
        p = pos[j]
        col = "#e8a91c" if "head" in name[j] else "#3366cc"
        ax.plot([p[a]], [p[b]], "o", color=col, ms=7 if "head" in name[j] else 5)
    ax.set_title(ttl)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("X (m)" if a == 0 else "Z (m)")
    ax.set_ylabel("Y (m)")
fig.tight_layout()
fig.savefig(OUT, dpi=110)
print(f"wrote {OUT}")
# Also print the key joint heights for the record.
for key in ("DEF-head", "DEF-hand.L", "DEF-hand.R", "DEF-hips"):
    j = next(j for j in joints if nodes[j].get("name") == key)
    print(key, np.round(pos[j], 3))
