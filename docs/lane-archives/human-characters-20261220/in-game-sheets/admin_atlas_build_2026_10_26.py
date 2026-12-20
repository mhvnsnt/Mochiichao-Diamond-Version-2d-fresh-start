import json, sys
sys.path.insert(0, ".")
from cut_atlas import find_runs, crop_cell
from PIL import Image

def trim_resize(im):
    # Trim near-background border by sampling corner colour, then resize.
    import numpy as np
    a = np.array(im.convert("RGB")).astype(int)
    bg = a[0, 0]
    mask = (abs(a - bg).sum(axis=2) > 30)
    ys, xs = np.where(mask)
    if len(ys) == 0:
        return im.resize((64, 64), Image.LANCZOS)
    cell = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    return cell.resize((64, 64), Image.LANCZOS)

def build(name, world_p, walk_p, battle_p, portrait_p, world_mode):
    world_im = Image.open(world_p).convert("RGBA")
    w, h = world_im.size
    if world_mode == "row":
        # Visually verified: 4 equal panels left-to-right front,left,back,right
        panels = [world_im.crop((i * w // 4, 0, (i + 1) * w // 4, h)) for i in range(4)]
        world_ordered = [trim_resize(panels[0]), trim_resize(panels[2]),
                         trim_resize(panels[1]), trim_resize(panels[3])]
    else:
        # Visually verified 2x2 grid: TL front, TR back, BL left, BR right
        panels = [world_im.crop((0, 0, w // 2, h // 2)), world_im.crop((w // 2, 0, w, h // 2)),
                  world_im.crop((0, h // 2, w // 2, h)), world_im.crop((w // 2, h // 2, w, h))]
        world_ordered = [trim_resize(p) for p in panels]
    walk_im = Image.open(walk_p).convert("RGBA")
    wh, hh = walk_im.size
    # Walk sheets are a single row of 4 frames; split equally (Voss verified 4 frames)
    steps = [trim_resize(walk_im.crop((i * wh // 4, 0, (i + 1) * wh // 4, hh))) for i in range(4)]
    battle = Image.open(battle_p).convert("RGBA").resize((64, 64), Image.LANCZOS)
    portrait = Image.open(portrait_p).convert("RGBA").resize((64, 64), Image.LANCZOS)
    cells = world_ordered + world_ordered + steps + [battle, portrait]
    names = ["world_front", "world_back", "world_left", "world_right",
             "walk_front_idle", "walk_back_idle", "walk_left_idle", "walk_right_idle",
             "walk_front_step", "walk_back_step", "walk_left_step", "walk_right_step",
             "battle", "portrait"]
    atlas = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    for i, c in enumerate(cells):
        atlas.paste(c, ((i % 4) * 64, (i // 4) * 64))
    out = f"admin-{name}-atlas-64x64-2026-10-26.png"
    atlas.save(out)
    man = {"atlas": out, "cell_size": 64,
           "cells": [{"index": i, "name": n} for i, n in enumerate(names)],
           "world": world_p, "walk": walk_p, "battle": battle_p, "portrait": portrait_p,
           "world_note": "Voss row order observed front,left,back,right remapped to front,back,left,right; Ferren 2x2 grid front,back,left,right",
           "walk_note": "walk frames are side-view step frames; Voss all four face right (verified visually)"}
    open(f"admin-{name}-atlas-manifest-2026-10-26.json", "w").write(json.dumps(man, indent=2))
    print("wrote", out, atlas.size, flush=True)

build("voss",
 "media-generation-admin-voss-world-v1-2026-10-26-0-33737524-926a-4074-9e38-eea1126d254e.webp",
 "media-generation-admin-voss-walk-v1-2026-10-26-0-fdd91f01-8ae7-4649-ac6a-4434e41ceda7.webp",
 "media-generation-admin-voss-battle-front-v1-202-0-c21e406f-60d1-4cb6-b4fe-029aaf7669e7.webp",
 "media-generation-admin-voss-portrait-v1-2026-10-0-ed0997d2-7413-4e59-9fed-4cfc6a6b01e1.webp", "row")
build("ferren",
 "media-generation-admin-ferren-world-v1-2026-10-0-947bfbb2-db10-4e37-b1c5-a4773c3ec2d0.webp",
 "media-generation-admin-ferren-walk-v1-2026-10-2-0-23806a14-8a98-49ff-9304-65b29d3f41d5.webp",
 "media-generation-admin-ferren-battle-front-v1-2-0-96e706d5-1e57-4e1a-a312-6d4d6c03699f.webp",
 "media-generation-admin-ferren-portrait-v1-2026-0-7cf23024-aee4-4a75-9144-e5b40db47ebe.webp", "grid")
