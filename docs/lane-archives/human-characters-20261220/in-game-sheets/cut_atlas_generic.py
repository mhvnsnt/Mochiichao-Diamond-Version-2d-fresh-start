#!/usr/bin/env python3
"""Generic atlas cutter: detect row bands by occupancy, then column runs per band.
Usage: cut_atlas_generic.py WALK BATTLE PORTRAIT --out NAME \
  --world B0:R0,B1:R0,... --steps B0:R1,...
B = band index (top to bottom), R = run index in that band.
Cells: world 4, walk idle (=world) + walk steps 4, battle, portrait = 14.
"""
import json, sys
sys.path.insert(0, ".")
from cut_atlas import find_runs, crop_cell
from PIL import Image
import numpy as np, argparse
p = argparse.ArgumentParser()
p.add_argument("walk"); p.add_argument("battle"); p.add_argument("portrait")
p.add_argument("--out", required=True); p.add_argument("--world", required=True); p.add_argument("--steps", required=True)
a = p.parse_args()
im = Image.open(a.walk).convert("RGBA")
w, h = im.size
arr = np.array(im.convert("RGB")).astype(int)
bg = (arr[:, :, 0] > 215) & (arr[:, :, 1] > 215) & (arr[:, :, 2] > 215)
row_frac = (~bg).mean(axis=1)
bands = []; inb = False; s = 0
for y, fr in enumerate(row_frac):
    if fr > 0.005 and not inb: inb = True; s = y
    elif fr <= 0.005 and inb: inb = False; bands.append((s, y - 1))
if inb: bands.append((s, h - 1))
print("bands:", bands)
runs_per = []
for (y0, y1) in bands:
    r = find_runs(im, slice(y0, y1 + 1))
    runs_per.append(r); print("band", y0, y1, r)
def cell(spec):
    b, r = [int(x) for x in spec.split(":")]
    y0, y1 = bands[b]
    return crop_cell(im, slice(y0, y1 + 1), runs_per[b][r])
world = [cell(s) for s in a.world.split(",")]
steps = [cell(s) for s in a.steps.split(",")]
battle = Image.open(a.battle).convert("RGBA").resize((64, 64), Image.LANCZOS)
portrait = Image.open(a.portrait).convert("RGBA").resize((64, 64), Image.LANCZOS)
cells = world + world + steps + [battle, portrait]
names = ["world_front", "world_back", "world_left", "world_right",
         "walk_front_idle", "walk_back_idle", "walk_left_idle", "walk_right_idle",
         "walk_front_step", "walk_back_step", "walk_left_step", "walk_right_step",
         "battle", "portrait"]
atlas = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
for i, c in enumerate(cells):
    atlas.paste(c, ((i % 4) * 64, (i // 4) * 64))
atlas.save(f"{a.out}-atlas-64x64.png")
manifest = {"atlas": f"{a.out}-atlas-64x64.png", "cell_size": 64,
            "cells": [{"index": i, "name": n} for i, n in enumerate(names)],
            "bands": bands, "runs_per_band": runs_per,
            "world": a.world, "steps": a.steps,
            "walk": a.walk, "battle": a.battle, "portrait": a.portrait}
open(f"{a.out}-atlas-manifest.json", "w").write(json.dumps(manifest, indent=2))
print("atlas written:", f"{a.out}-atlas-64x64.png")
