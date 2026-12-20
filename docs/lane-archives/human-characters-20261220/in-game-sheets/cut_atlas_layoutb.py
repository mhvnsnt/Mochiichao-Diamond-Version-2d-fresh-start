#!/usr/bin/env python3
"""Layout-(b) atlas cutter: top row = front idle/step + back idle/step,
bottom row = left idle/step + right idle/step (Mochiko / Mom East Asian style).
Reuses find_runs/crop_cell from cut_atlas.py. No regular-grid assumption:
runs are detected, mapping is printed for eye-check.
Usage:
  python3 cut_atlas_layoutb.py WALK BATTLE PORTRAIT --out NAME
Cells: world front=top0, back=top2, left=bottom0, right=bottom2;
walk idle = world; walk steps = top1, top3, bottom1, bottom3; battle; portrait.
"""
import json, sys
sys.path.insert(0, ".")
from cut_atlas import find_runs, crop_cell
from PIL import Image
import argparse
p = argparse.ArgumentParser()
p.add_argument("walk"); p.add_argument("battle"); p.add_argument("portrait")
p.add_argument("--out", required=True)
a = p.parse_args()
im = Image.open(a.walk).convert("RGBA")
h = im.size[1]
top = find_runs(im, slice(0, h // 2))
bot = find_runs(im, slice(h // 2, h))
print("top runs:", top)
print("bottom runs:", bot)
top_band, bot_band = slice(0, h // 2), slice(h // 2, h)
world = [crop_cell(im, top_band, top[0]), crop_cell(im, top_band, top[2]),
         crop_cell(im, bot_band, bot[0]), crop_cell(im, bot_band, bot[2])]
steps = [crop_cell(im, top_band, top[1]), crop_cell(im, top_band, top[3]),
         crop_cell(im, bot_band, bot[1]), crop_cell(im, bot_band, bot[3])]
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
manifest = {"atlas": f"{a.out}-atlas-64x64.png", "cell_size": 64, "layout": "b",
            "cells": [{"index": i, "name": n} for i, n in enumerate(names)],
            "top_runs": top, "bottom_runs": bot,
            "world": "top0,top2,bottom0,bottom2", "steps": "top1,top3,bottom1,bottom3"}
open(f"{a.out}-atlas-manifest.json", "w").write(json.dumps(manifest, indent=2))
print("atlas written:", f"{a.out}-atlas-64x64.png")
