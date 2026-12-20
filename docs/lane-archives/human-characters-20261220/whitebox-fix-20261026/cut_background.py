#!/usr/bin/env python3
"""White-box fix for human in-game atlases (2026-10-26).

Problem: all 12 human atlases x 14 cells = 168 cells are 0.0% transparent;
the cutter detected the light-grey background but never set it transparent,
so PixiWorldCanvas draws the whole 64x64 square (the white box).

Method (no hand edits, no chroma-key hack on figure pixels):
per 64x64 cell, seed = median of the 4 corner pixels; flood-fill from the
cell border through pixels whose RGB distance to the seed is <= TOL.
Only border-connected background is removed, so interior light pixels that
belong to the figure (enclosed by outline) are never eaten. Masked pixels
get alpha=0 with RGB untouched; every other pixel is byte-identical.

Outputs: fixed PNGs + verification JSON + dark-background composites.
"""
import json, math, os, shutil, sys
from collections import deque
from PIL import Image

TOL = 20
SRC_DIR = os.path.expanduser(
    "~/workspace/mochiichao-work/pages-build/main-clone-publish19/"
    "src/assets/human-characters/in-game-sheets")
OUT_DIR = os.path.expanduser(
    "~/workspace/mochiichao-work/human-characters/whitebox-fix-20261026")
ORIG_DIR = os.path.join(OUT_DIR, "originals")
FIX_DIR = os.path.join(OUT_DIR, "fixed")


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def cut_cell(cell):
    """cell: RGBA Image 64x64. Returns (new_cell, mask_count, seed)."""
    px = cell.load()
    corners = [px[0, 0][:3], px[63, 0][:3], px[0, 63][:3], px[63, 63][:3]]
    # per-channel median of the 4 corners (mean of middle two, sorted)
    seed = tuple((sorted(c[i] for c in corners)[1] + sorted(c[i] for c in corners)[2]) // 2
                 for i in range(3))
    w, h = cell.size
    seen = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if dist(px[x, y][:3], seed) <= TOL and not seen[y][x]:
                seen[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if dist(px[x, y][:3], seed) <= TOL and not seen[y][x]:
                seen[y][x] = True
                q.append((x, y))
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx]:
                if dist(px[nx, ny][:3], seed) <= TOL:
                    seen[ny][nx] = True
                    q.append((nx, ny))
    out = cell.copy()
    opx = out.load()
    n = 0
    for y in range(h):
        for x in range(w):
            if seen[y][x]:
                opx[x, y] = (opx[x, y][0], opx[x, y][1], opx[x, y][2], 0)
                n += 1
    return out, n, seed


def main():
    os.makedirs(ORIG_DIR, exist_ok=True)
    os.makedirs(FIX_DIR, exist_ok=True)
    report = {}
    for mf_path in sorted(os.path.join(SRC_DIR, f)
                          for f in os.listdir(SRC_DIR) if f.endswith("-manifest.json")):
        m = json.load(open(mf_path))
        png = m["atlas"]
        src = os.path.join(SRC_DIR, png)
        shutil.copy(src, os.path.join(ORIG_DIR, png))
        im = Image.open(src).convert("RGBA")
        cs = m.get("cell_size", 64)
        cols = im.size[0] // cs
        cells = m["cells"]
        fixed = im.copy()
        entry = {"cells": []}
        for i, c in enumerate(cells):
            x0, y0 = (i % cols) * cs, (i // cols) * cs
            cell = im.crop((x0, y0, x0 + cs, y0 + cs))
            before = sum(1 for p in cell.getdata() if p[3] == 0)
            new_cell, masked, seed = cut_cell(cell)
            after = sum(1 for p in new_cell.getdata() if p[3] == 0)
            # figure-pixel integrity: non-masked pixels byte-identical
            changed_outside = 0
            old_data, new_data = list(cell.getdata()), list(new_cell.getdata())
            for o, n in zip(old_data, new_data):
                if n[3] != 0 and o != n:
                    changed_outside += 1
            fixed.paste(new_cell, (x0, y0))
            entry["cells"].append({
                "name": c.get("name", i),
                "seed": seed,
                "transparent_before_pct": round(100 * before / (cs * cs), 1),
                "transparent_after_pct": round(100 * after / (cs * cs), 1),
                "masked_px": masked,
                "changed_outside_mask": changed_outside,
            })
        fixed.save(os.path.join(FIX_DIR, png))
        # dark-background composite for eye-check
        comp = Image.new("RGBA", im.size, (20, 20, 40, 255))
        comp.alpha_composite(fixed)
        comp.convert("RGB").save(
            os.path.join(FIX_DIR, png.replace(".png", "-on-dark.png")))
        report[png] = entry
        low = [c["name"] for c in entry["cells"] if c["transparent_after_pct"] < 25]
        print(f"{png}: {len(cells)} cells, low-transparency cells: {low}")
    json.dump(report, open(os.path.join(OUT_DIR, "verification.json"), "w"), indent=1)
    print("done.")


if __name__ == "__main__":
    main()
