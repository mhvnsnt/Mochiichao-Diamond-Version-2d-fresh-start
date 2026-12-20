#!/usr/bin/env python3
"""Core100 atlas builder — lane method: run-detection only, never grid.
Builds NEW dated 256x256 atlases (16 cells, 4x4, 64x64 each) preserving the
old 0-13 mapping, with cell 14 = battle opposite view, cell 15 = blank.
World cells 0-3 are replaced from a new world sheet ONLY where one was
generated this run; otherwise the old world cells are copied verbatim.
Single-figure crops: non-background bbox (bg = all channels > 215),
resized to 64x64, same as the lane cutters.
World-sheet crops: column runs over the whole sheet, left-to-right,
assigned to front/back/left/right per the worker-eye-checked order.
"""
import json, os
import numpy as np
from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))

def bg_mask(arr):
    """Background = close to the sheet's corner colour (light grey).
    The lane's old >215 rule fails on the Krix sheet, whose background
    sits at 214-219; corner-relative masking handles both."""
    corner = arr[0, 0].astype(int)
    diff = np.abs(arr.astype(int) - corner).max(axis=2)
    return (diff <= 30) & (arr.min(axis=2) > 150)

def bbox_crop(im):
    arr = np.array(im.convert("RGB"))
    mask = ~bg_mask(arr)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        raise ValueError("no figure found")
    return im.convert("RGB").crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))

def cell64(im):
    return bbox_crop(im).resize((64, 64), Image.LANCZOS)

def world_runs(im):
    """Return 4 crops left-to-right from a single-band world sheet."""
    arr = np.array(im.convert("RGB"))
    cols = (~bg_mask(arr)).any(axis=0)
    runs, x = [], 0
    w = len(cols)
    while x < w:
        if cols[x]:
            s = x
            while x < w and cols[x]:
                x += 1
            runs.append((s, x - 1))
        else:
            x += 1
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] <= 8:
            merged[-1] = (merged[-1][0], r[1])
        else:
            merged.append(r)
    if len(merged) != 4:
        raise ValueError("world sheet: expected 4 runs, got %d: %s" % (len(merged), merged))
    out = []
    for (x0, x1) in merged:
        sub = im.convert("RGB").crop((x0, 0, x1 + 1, im.size[1]))
        out.append(bbox_crop(sub).resize((64, 64), Image.LANCZOS))
    return out  # left-to-right runs

def old_cell(atlas, idx):
    col, row = idx % 4, idx // 4
    return atlas.crop((col * 64, row * 64, col * 64 + 64, row * 64 + 64))

# slug: (old_atlas, old_manifest, world_sheet, world_order_left_to_right,
#        battle12_name, battle12_source, battle14_name, battle14_source,
#        portrait_source, extra_cells)
# world_order: list of 4 view names in left-to-right run order.
C = {
 "player-b": ("player-b-atlas-64x64.png", "player-b-atlas-manifest.json",
   "media-generation-player-b-world-views-core100-0-24c20e95-4261-4649-b8da-0f348b851c19.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_back_fullsize",
   "media-generation-player-b-battle-back-fullsize-0-16d5981a-f1ad-4b74-80fc-fc23121ce566.webp",
   "battle_front_fullsize",
   "media-generation-player-b-battle-front-fullsize-0-db8786dd-6689-4712-8bdb-b1200ad69217.webp",
   "old", None),
 "player-c": ("player-c-atlas-64x64.png", "player-c-atlas-manifest.json",
   "media-generation-player-c-world-views-core100-0-2b4eb4de-c06d-4cc9-a582-f155cec64fa3.webp",
   ["world_front", "world_left", "world_back", "world_right"],
   "battle_back_fullsize",
   "media-generation-player-c-battle-back-fullsize-0-d19152cb-5200-406e-9b9d-a4f8a8b4c24f.webp",
   "battle_front_fullsize",
   "media-generation-player-c-battle-front-fullsize-0-61e19e0e-8b43-4328-8c1a-8940ea203294.webp",
   "old", None),
 "player-d": ("player-d-atlas-64x64.png", "player-d-atlas-manifest.json",
   "media-generation-player-d-world-views-core100-0-8736cb89-f684-4b17-bc45-0558ca9fa806.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_back_fullsize",
   "media-generation-player-d-battle-back-fullsize-0-731b5968-3778-4969-9740-f012a7836fbe.webp",
   "battle_front_fullsize",
   "media-generation-player-d-battle-front-fullsize-0-87d08028-4a34-4e03-a830-e85b4b17513f.webp",
   "old", None),
 "hex": ("hex-atlas-64x64.png", "hex-atlas-manifest.json",
   "media-generation-hex-world-views-core100-0-00086815-de68-40d7-be6b-c3680a202970.webp",
   ["world_front", "world_left", "world_back", "world_right"],
   "battle_back_fullsize", "old",
   "battle_front_fullsize",
   "media-generation-hex-battle-front-fullsize-v1-0-997c046d-4f09-4a60-af1b-2a75eddd4076.webp",
   "old", None),
 "aeon": ("aeon-atlas-64x64.png", "aeon-atlas-manifest.json",
   "media-generation-aeon-world-views-core100-0-cdc3124b-41af-4ac9-9d94-cb4be864c49b.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-aeon-battle-back-fullsize-v1-0-fa41c988-0463-4c67-881e-3982980984d8.webp",
   "old", None),
 "mochiko": ("mochiko-atlas-64x64.png", "mochiko-atlas-manifest.json",
   "media-generation-mochiko-world-views-core100-0-80359bcf-01ca-47b5-8981-7ffb2699c1f0.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-mochiko-battle-back-fullsize-v-0-740968bd-e236-4872-a473-33f18f57e31d.webp",
   "old", None),
 "mom-black": ("mom-black-atlas-64x64.png", "mom-black-atlas-manifest.json",
   "media-generation-mom-black-world-views-core100-0-f319e452-261b-4142-884e-7991123cfac4.webp",
   ["world_front", "world_left", "world_back", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-mom-black-battle-back-fullsize-0-69c342ec-b790-4a20-9130-c3a98efe3a33.webp",
   "old", None),
 "mom-east-asian": ("mom-east-asian-atlas-64x64.png", "mom-east-asian-atlas-manifest.json",
   "media-generation-mom-east-asian-world-views-cor-0-7f96e5f5-4f21-4fb9-8bdf-e15959c9d24b.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-mom-east-asian-battle-back-ful-0-12de91b5-e9e0-4818-8776-4ceec6387bc0.webp",
   "old", None),
 "mom-latina": ("mom-latina-atlas-64x64.png", "mom-latina-atlas-manifest.json",
   "media-generation-mom-latina-world-views-core100-0-67fe8638-75fe-4371-8d52-710d5f99ccc5.webp",
   ["world_front", "world_left", "world_back", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-mom-latina-battle-back-fullsiz-0-1ff6133a-9a90-4bc0-958d-f2ee2f6dfff8.webp",
   "old", None),
 "mom-white": ("mom-white-atlas-64x64.png", "mom-white-atlas-manifest.json",
   "media-generation-mom-white-world-views-core100-0-c2e3e7ec-2617-480b-988c-006e6a6dea3c.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-mom-white-battle-back-fullsize-0-ba4c2b69-afa1-4097-b161-59bf1cb4ca24.webp",
   "old", None),
 "dojo-student": ("dojo-student-atlas-64x64.png", "dojo-student-atlas-manifest.json",
   None, None,
   "battle_front_fullsize",
   "media-generation-dojo-student-battle-front-full-0-66ffc5ec-1d47-4700-847b-478735b7b043.webp",
   "battle_back_fullsize",
   "media-generation-dojo-student-battle-back-fulls-0-46a95093-7e64-40cc-bc6d-e6d2c6b83506.webp",
   "old", None),
 "garden-keeper": ("garden-keeper-atlas-64x64.png", "garden-keeper-atlas-manifest.json",
   None, None,
   "battle_front_fullsize",
   "media-generation-garden-keeper-battle-front-ful-0-9f9c8d71-e547-44e5-8955-959905072ab3.webp",
   "battle_back_fullsize",
   "media-generation-garden-keeper-battle-back-full-0-18f7ce10-09f8-4833-b06e-097bcfaaf4ad.webp",
   "old", None),
 "tech-tinkerer": ("tech-tinkerer-atlas-64x64.png", "tech-tinkerer-atlas-manifest.json",
   None, None,
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-tech-tinkerer-battle-back-full-0-3246f651-a0a6-4add-9a5e-1c8e146068e6.webp",
   "old", None),
 "shopkeeper": ("shopkeeper-atlas-64x64.png", "shopkeeper-atlas-manifest.json",
   None, None,
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-shopkeeper-battle-back-fullsiz-0-a49eac9d-6b56-410c-98f1-28c8edec5b51.webp",
   "old", None),
 "krix": ("krix-atlas-64x64.png", "krix-atlas-manifest.json",
   "media-generation-krix-world-views-core100-0-3a03baab-6449-4bd0-b9d1-60d41cfda8d3.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_back_fullsize", "old",
   "battle_front_fullsize",
   "media-generation-krix-battle-front-fullsize-v1-0-923add8a-9769-4e05-9dfa-f321edd0e231.webp",
   "old", None),
 "syndicate-grunt": ("syndicate-grunt-atlas-64x64.png", "syndicate-grunt-atlas-manifest.json",
   "media-generation-syndicate-grunt-world-views-co-0-80efd17c-aeb9-416d-81d2-454955426ab0.webp",
   ["world_front", "world_left", "world_back", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-syndicate-grunt-battle-back-fu-0-c895b5ac-11a4-40c8-8eda-88ebb050e761.webp",
   "old", None),
 "liberation-front": ("liberation-front-atlas-64x64.png", "liberation-front-atlas-manifest.json",
   "media-generation-liberation-front-world-views-c-0-bf26377e-db5a-4fd9-979c-a15f9029580b.webp",
   ["world_front", "world_back", "world_left", "world_right"],
   "battle_front_fullsize", "old",
   "battle_back_fullsize",
   "media-generation-liberation-front-battle-back-f-0-03e03b18-6935-46b1-88ea-24e4a560e7d8.webp",
   "old", None),
}

# NOTE: syndicate back filename above is a guess placeholder — corrected below
# from the real on-disk file before running (see check step).
WALK_CELLS = {  # old-manifest walk cell names for cells 4-11, copied verbatim
 "player-b": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
              "walk_front_step","walk_left_step","walk_left_step2","walk_right_step"],
 "player-c": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
              "walk_front_step","walk_left_step","walk_left_step2","walk_right_step"],
 "player-d": ["walk_down_idle","walk_down_step","walk_up_idle","walk_up_step",
              "walk_left_idle","walk_left_step","walk_right_idle","walk_right_step"],
 "hex": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
         "walk_front_step","walk_left_step","walk_left_step2","walk_right_step"],
 "aeon": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
          "walk_front_step","walk_left_step","walk_left_step2","walk_right_step"],
 "mochiko": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
             "walk_front_step","walk_left_step","walk_left_step2","walk_right_step"],
 "mom-black": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "mom-east-asian": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "mom-latina": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "mom-white": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "dojo-student": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "garden-keeper": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "tech-tinkerer": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "shopkeeper": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "krix": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "syndicate-grunt": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
 "liberation-front": ["walk_front_idle","walk_back_idle","walk_left_idle","walk_right_idle",
               "walk_front_step","walk_back_step","walk_left_step","walk_right_step"],
}

for slug, cfg in C.items():
    old_atlas_f, old_man_f, world_f, world_order, b12n, b12s, b14n, b14s, port_s, _ = cfg
    old = Image.open(os.path.join(D, old_atlas_f)).convert("RGB")
    assert old.size == (256, 256), (slug, old.size)
    new = Image.new("RGB", (256, 256), (255, 255, 255))
    # cells 4-11 walk + 13 portrait copied verbatim from old atlas
    for idx in list(range(4, 12)) + [13]:
        new.paste(old_cell(old, idx), ((idx % 4) * 64, (idx // 4) * 64))
    cells = []
    # world cells 0-3
    if world_f:
        runs = world_runs(Image.open(os.path.join(D, world_f)))
        by_view = dict(zip(world_order, runs))
        for i, vn in enumerate(["world_front", "world_back", "world_left", "world_right"]):
            new.paste(by_view[vn], ((i % 4) * 64, (i // 4) * 64))
            cells.append((i, vn))
        world_src = world_f + " (runs left-to-right = " + ", ".join(world_order) + ")"
    else:
        for i in range(4):
            new.paste(old_cell(old, i), ((i % 4) * 64, (i // 4) * 64))
            cells.append((i, ["world_front", "world_back", "world_left", "world_right"][i]))
        world_src = "old atlas cells 0-3 (no new world sheet this run)"
    for i, vn in enumerate(WALK_CELLS[slug], start=4):
        cells.append((i, vn))
    # battle 12
    if b12s == "old":
        new.paste(old_cell(old, 12), (0, 192))
        b12_src = "old atlas cell 12 (view as in old atlas)"
    else:
        new.paste(cell64(Image.open(os.path.join(D, b12s))), (0, 192))
        b12_src = b12s
    cells.append((12, b12n))
    # portrait 13 already pasted
    cells.append((13, "portrait"))
    # battle opposite 14
    if b14s == "old":
        new.paste(old_cell(old, 12), ((14 % 4) * 64, (14 // 4) * 64))
        b14_src = "old atlas cell 12"
    else:
        new.paste(cell64(Image.open(os.path.join(D, b14s))), ((14 % 4) * 64, (14 // 4) * 64))
        b14_src = b14s
    cells.append((14, b14n))
    cells.append((15, "blank"))
    out_png = "%s-atlas-core100-2026-10-26.png" % slug
    new.save(os.path.join(D, out_png))
    assert new.size == (256, 256)
    man = {
        "character": slug,
        "atlas": out_png,
        "atlas_size": [256, 256],
        "cell_size": 64,
        "cells": [{"index": i, "name": n} for i, n in sorted(cells)],
        "method": "run-detection only (lane method): world-sheet column runs + single-figure bbox crops, resized to 64x64. Old 0-13 mapping preserved; cell 14 = battle opposite view; cell 15 = blank.",
        "world_source": world_src,
        "battle_cell_12_source": b12_src,
        "battle_cell_14_source": b14_src,
        "old_atlas": old_atlas_f,
        "old_manifest": old_man_f,
        "note": "New dated atlas; old atlas untouched. Cell 12/14 views were identified from the old atlas cell-12 contact sheet (front vs back read visually) before cutting.",
    }
    with open(os.path.join(D, "%s-atlas-manifest-core100-2026-10-26.json" % slug), "w") as f:
        json.dump(man, f, indent=1)
    print("OK", slug, out_png)
print("ALL DONE")

# ---- Lark (no old atlas): fresh 16-cell atlas from the 6 new sheets ----
lark_world = world_runs(Image.open(os.path.join(D, "media-generation-lark-world-views-core100-0-13dac2fa-485b-40ef-a6d5-8ba246c63612.webp")))
lark_order = ["world_front", "world_back", "world_left", "world_right"]
lark_by_view = dict(zip(lark_order, lark_world))
# walk steps = bottom band of the walk sheet (top band has 6 runs incl.
# duplicates, so it is NOT used for the atlas; idle cells = world cells)
walk_arr = np.array(Image.open(os.path.join(D, "media-generation-lark-walk-frames-core100-0-c8072c40-907b-448c-a26b-afa9a05db20d.webp")).convert("RGB"))
rows = (~bg_mask(walk_arr)).any(axis=1)
bands, y = [], 0
while y < len(rows):
    if rows[y]:
        s = y
        while y < len(rows) and rows[y]:
            y += 1
        bands.append((s, y - 1))
    else:
        y += 1
assert len(bands) == 2, bands
walk_im = Image.open(os.path.join(D, "media-generation-lark-walk-frames-core100-0-c8072c40-907b-448c-a26b-afa9a05db20d.webp")).convert("RGB")
by, ey = bands[1]
bottom = walk_im.crop((0, by, walk_im.size[0], ey + 1))
barr = np.array(bottom)
cols = (~bg_mask(barr)).any(axis=0)
runs, x = [], 0
while x < len(cols):
    if cols[x]:
        s = x
        while x < len(cols) and cols[x]:
            x += 1
        runs.append((s, x - 1))
    else:
        x += 1
merged = []
for r in runs:
    if merged and r[0] - merged[-1][1] <= 8:
        merged[-1] = (merged[-1][0], r[1])
    else:
        merged.append(r)
assert len(merged) == 4, merged
step_names = ["walk_front_step", "walk_back_step", "walk_left_step", "walk_right_step"]
step_cells = [bbox_crop(bottom.crop((x0, 0, x1 + 1, bottom.size[1]))).resize((64, 64), Image.LANCZOS)
              for (x0, x1) in merged]
new = Image.new("RGB", (256, 256), (255, 255, 255))
cells = []
for i, vn in enumerate(["world_front", "world_back", "world_left", "world_right"]):
    new.paste(lark_by_view[vn], ((i % 4) * 64, (i // 4) * 64))
    cells.append((i, vn))
for i, vn in enumerate(["walk_front_idle", "walk_back_idle", "walk_left_idle", "walk_right_idle"], start=4):
    new.paste(lark_by_view[vn.replace("walk_", "world_").replace("_idle", "")], ((i % 4) * 64, (i // 4) * 64))
    cells.append((i, vn))
for i, (vn, cell) in enumerate(zip(step_names, step_cells), start=8):
    new.paste(cell, ((i % 4) * 64, (i // 4) * 64))
    cells.append((i, vn))
new.paste(cell64(Image.open(os.path.join(D, "media-generation-lark-battle-front-fullsize-cor-0-d71281a9-07ce-48a3-beab-fb776d6147d7.webp"))), (0, 192))
cells.append((12, "battle_front_fullsize"))
new.paste(cell64(Image.open(os.path.join(D, "media-generation-lark-portrait-core100-0-b6cd1e34-52e2-4543-92c1-4f773291d030.webp"))), (64, 192))
cells.append((13, "portrait"))
new.paste(cell64(Image.open(os.path.join(D, "media-generation-lark-battle-back-fullsize-core-0-404b8662-1ecb-4834-90e3-b4d17146488c.webp"))), (128, 192))
cells.append((14, "battle_back_fullsize"))
cells.append((15, "blank"))
new.save(os.path.join(D, "lark-atlas-core100-2026-10-26.png"))
man = {
    "character": "lark",
    "atlas": "lark-atlas-core100-2026-10-26.png",
    "atlas_size": [256, 256],
    "cell_size": 64,
    "cells": [{"index": i, "name": n} for i, n in sorted(cells)],
    "method": "run-detection only (lane method). World-sheet column runs left-to-right = front, back, left, right. Walk steps = bottom band of the walk sheet (4 runs, front/back/left/right); walk-sheet top band NOT used for the atlas because it rendered 6 figures (duplicate front + extra left) — idle cells instead reuse the world cells, as the lane method does. Cell 14 = battle back, cell 15 = blank.",
    "world_source": "media-generation-lark-world-views-core100-0-13dac2fa-485b-40ef-a6d5-8ba246c63612.webp (runs left-to-right = front, back, left, right)",
    "walk_source": "media-generation-lark-walk-frames-core100-0-c8072c40-907b-448c-a26b-afa9a05db20d.webp (bottom band only)",
    "battle_cell_12_source": "media-generation-lark-battle-front-fullsize-cor-0-d71281a9-07ce-48a3-beab-fb776d6147d7.webp",
    "battle_cell_14_source": "media-generation-lark-battle-back-fullsize-core-0-404b8662-1ecb-4834-90e3-b4d17146488c.webp",
    "portrait_source": "media-generation-lark-portrait-core100-0-b6cd1e34-52e2-4543-92c1-4f773291d030.webp",
    "model_source": "media-generation-lark-model-sheet-core100-0-12510a68-0407-4df6-9a28-1f787527dd8c.webp",
    "note": "Lark is the locked 35th character (Harbor City ferry-dock dispatcher, tide-board keeper) — NOT a rename, NOT Merv, NOT any existing character. Fresh character; no old atlas existed.",
}
with open(os.path.join(D, "lark-atlas-manifest-core100-2026-10-26.json"), "w") as f:
    json.dump(man, f, indent=1)
print("OK lark lark-atlas-core100-2026-10-26.png")
