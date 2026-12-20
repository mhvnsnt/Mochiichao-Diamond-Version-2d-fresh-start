#!/usr/bin/env python3
"""Cell-mapping cutter for human in-game sheets.

Industry-standard equivalent of a texture-packer trim step, built
locally with Pillow (no download, no paid tool):
- Splits a sheet into horizontal bands (walk sheets: top idle row,
  bottom step row) by row occupancy.
- Finds each character's column run per band by non-background
  occupancy (background = light grey, all channels > 215).
- Crops each run's bounding box, resizes to 64x64, and assembles a
  256x256 atlas (14 cells, same layout as player A/B/C/D/Hex).
- Writes a JSON manifest naming every cell.

Usage (Aeon example, walk sheet with 6 top runs + 4 bottom runs):
  python3 cut_atlas.py aeon-walk.webp aeon-battle.webp aeon-portrait.webp \
    --world 0,2,4,5 --steps 0,1,2,3 --out aeon
World indices are into the top-band runs, step indices into the
bottom-band runs. No cell is assumed from a regular grid — runs are
detected from the image itself, and the mapping is printed so a
human can eye-check it before the atlas is used.
"""
import json, sys
from PIL import Image
import numpy as np

def find_runs(im, band):
    a = np.array(im.convert("RGB")).astype(int)
    bg = (a[:, :, 0] > 215) & (a[:, :, 1] > 215) & (a[:, :, 2] > 215)
    col_frac = (~bg[band]).mean(axis=0)
    runs, inrun, start = [], False, 0
    for x, f in enumerate(col_frac):
        if f > 0.02 and not inrun:
            inrun, start = True, x
        elif f <= 0.02 and inrun:
            inrun = False
            runs.append((start, x - 1))
    if inrun:
        runs.append((start, len(col_frac) - 1))
    # drop 1px noise runs
    return [r for r in runs if r[1] - r[0] > 20]

def crop_cell(im, band, run):
    y0, y1 = band.start, band.stop
    # trim vertically within the band by row occupancy of this run
    a = np.array(im.convert("RGB")).astype(int)
    bg = (a[:, :, 0] > 215) & (a[:, :, 1] > 215) & (a[:, :, 2] > 215)
    sub = ~bg[y0:y1, run[0]:run[1] + 1]
    rows = sub.any(axis=1)
    ys = np.where(rows)[0]
    if len(ys):
        y0, y1 = y0 + ys[0], y0 + ys[-1] + 1
    cell = im.crop((run[0], y0, run[1] + 1, y1)).convert("RGBA")
    return cell.resize((64, 64), Image.LANCZOS)

if __name__ == "__main__":
    walk_p, battle_p, portrait_p = sys.argv[1:4]
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("walk"); p.add_argument("battle"); p.add_argument("portrait")
    p.add_argument("--world", required=True, help="top-run indices front,back,left,right")
    p.add_argument("--steps", required=True, help="bottom-run indices front,back,left,right")
    p.add_argument("--out", required=True)
    a = p.parse_args(sys.argv[1:])
    im = Image.open(a.walk).convert("RGBA")
    h = im.size[1]
    top_runs = find_runs(im, slice(0, h // 2))
    bot_runs = find_runs(im, slice(h // 2, h))
    print("top runs:", top_runs)
    print("bottom runs:", bot_runs)
    wi = [int(x) for x in a.world.split(",")]
    si = [int(x) for x in a.steps.split(",")]
    world = [crop_cell(im, slice(0, h // 2), top_runs[i]) for i in wi]
    steps = [crop_cell(im, slice(h // 2, h), bot_runs[i]) for i in si]
    battle = Image.open(a.battle).convert("RGBA").resize((64, 64), Image.LANCZOS)
    portrait = Image.open(a.portrait).convert("RGBA").resize((64, 64), Image.LANCZOS)
    # atlas order: world 4, walk idle (=world) + walk step 4, battle, portrait = 14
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
                "top_runs": top_runs, "bottom_runs": bot_runs,
                "world_indices": wi, "step_indices": si}
    open(f"{a.out}-atlas-manifest.json", "w").write(json.dumps(manifest, indent=2))
    print("atlas written:", f"{a.out}-atlas-64x64.png")
