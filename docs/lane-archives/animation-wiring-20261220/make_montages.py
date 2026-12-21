"""Contact sheets for proof eye-check: 12 renders per sheet (4x3), labelled.
Usage: python3 make_montages.py <render_list.json> <previews_dir> <outdir>
Writes sheet-NN.png + sheet_index.json (sheet -> [png paths])."""
import json, sys, os
from PIL import Image, ImageDraw
rl = json.load(open(sys.argv[1]))
prev_dir, outdir = sys.argv[2], sys.argv[3]
os.makedirs(outdir, exist_ok=True)
pngs = []
for e in rl:
    for cam in e['cameras']:
        p = e['png_base'] + f"-{cam}.png"
        if os.path.exists(p):
            pngs.append(p)
pngs.sort()
print("pngs:", len(pngs))
index = {}
COLS, ROWS, CELL, LABEL = 4, 3, 512, 28
for si in range(0, len(pngs), COLS*ROWS):
    batch = pngs[si:si+COLS*ROWS]
    sheet = Image.new('RGB', (COLS*CELL, ROWS*(CELL+LABEL)), (40, 40, 44))
    d = ImageDraw.Draw(sheet)
    for k, p in enumerate(batch):
        r, c = divmod(k, COLS)
        im = Image.open(p).convert('RGB')
        sheet.paste(im, (c*CELL, r*(CELL+LABEL)+LABEL))
        d.text((c*CELL+6, r*(CELL+LABEL)+6), os.path.basename(p)[:64], fill=(255, 255, 0))
    name = f"sheet-{si//(COLS*ROWS):02d}.png"
    sheet.save(os.path.join(outdir, name))
    index[name] = batch
    print("wrote", name, len(batch))
json.dump(index, open(os.path.join(outdir, 'sheet_index.json'), 'w'), indent=1)
