#!/usr/bin/env python3
"""Core100 batch show sheets (HTML, one per generation batch).
Each sheet shows its images, its skin-tone count, and its eye-check flags.
Worker eye-check is draft only; Mars eye-check still owed on every sheet."""
import os
D = os.path.dirname(os.path.abspath(__file__))

BATCHES = [
 (1, "Players B + C", "light 1 (Player B), warm medium tan 1 (Player C)",
  ["media-generation-player-b-battle-front-fullsize-0-db8786dd-6689-4712-8bdb-b1200ad69217.webp",
   "media-generation-player-b-world-views-core100-0-24c20e95-4261-4649-b8da-0f348b851c19.webp",
   "media-generation-player-c-battle-front-fullsize-0-61e19e0e-8b43-4328-8c1a-8940ea203294.webp",
   "media-generation-player-c-world-views-core100-0-2b4eb4de-c06d-4cc9-a582-f155cec64fa3.webp"],
  ["Player B world trousers read dark navy rather than black (minor).",
   "Player B tech backpack with two glowing cubes present — KEPT lock.",
   "Player C world order actually rendered front, left, back, right — atlas maps actual order."]),
 (2, "Player D, Hex, Aeon", "light 1 (Player D), dark brown 2 (Hex, Aeon)",
  ["media-generation-player-d-battle-front-fullsize-0-87d08028-4a34-4e03-a830-e85b4b17513f.webp",
   "media-generation-player-d-world-views-core100-0-8736cb89-f684-4b17-bc45-0558ca9fa806.webp",
   "media-generation-hex-world-views-core100-0-00086815-de68-40d7-be6b-c3680a202970.webp",
   "media-generation-aeon-world-views-core100-0-cdc3124b-41af-4ac9-9d94-cb4be864c49b.webp"],
  ["Player D battle front is taller/slimmer than the chibi world sheet — full-size battle default.",
   "Hex world order actually rendered front, left, back, right — atlas maps actual order.",
   "Aeon data tablet appears in the front view only."]),
 (3, "Mochiko, Mom Black, Mom East Asian (world)", "warm brown 1 (Mochiko, held v2), dark brown 1 (Mom Black), light 1 (Mom East Asian)",
  ["media-generation-mochiko-world-views-core100-0-80359bcf-01ca-47b5-8981-7ffb2699c1f0.webp",
   "media-generation-mom-black-world-views-core100-0-f319e452-261b-4142-884e-7991123cfac4.webp",
   "media-generation-mom-black-battle-back-fullsize-0-69c342ec-b790-4a20-9130-c3a98efe3a33.webp",
   "media-generation-mom-east-asian-world-views-cor-0-7f96e5f5-4f21-4fb9-8bdf-e15959c9d24b.webp"],
  ["Mochiko twin tails have PINK tips (also in the v1 front) — not in the held v2 description.",
   "Mochiko backpack renders as a clear dome capsule carrier, not the dark navy capsule backpack of the battle-back; front jacket open with teal panel vs v1 front's white shirt.",
   "Mochiko world sheet follows held v2 (warm brown skin, teal eyes), not the v1 front (light skin, brown eyes) — v1-vs-v2, not new drift.",
   "Mom Black / Mom East Asian backs are true backs (no face visible)."]),
 (4, "Mom East Asian (back), Mom Latina, Mom White (world)", "light 1 (Mom East Asian, back only in this batch), warm brown 1 (Mom Latina), pale freckled 1 (Mom White)",
  ["media-generation-mom-east-asian-battle-back-ful-0-12de91b5-e9e0-4818-8776-4ceec6387bc0.webp",
   "media-generation-mom-latina-world-views-core100-0-67fe8638-75fe-4371-8d52-710d5f99ccc5.webp",
   "media-generation-mom-latina-battle-back-fullsiz-0-1ff6133a-9a90-4bc0-958d-f2ee2f6dfff8.webp",
   "media-generation-mom-white-world-views-core100-0-c2e3e7ec-2617-480b-988c-006e6a6dea3c.webp"],
  ["All backs are true backs (no face visible). Mom East Asian spans batches 3 (world) and 4 (back) — do not double-count her as two characters in a combined total."]),
 (5, "Mom White (back), Dojo, Garden, Tech (backs)", "pale freckled 1 (Mom White), medium-brown 2 (Dojo Student, Garden Keeper), light 1 (Tech Tinkerer)",
  ["media-generation-mom-white-battle-back-fullsize-0-ba4c2b69-afa1-4097-b161-59bf1cb4ca24.webp",
   "media-generation-dojo-student-battle-back-fulls-0-46a95093-7e64-40cc-bc6d-e6d2c6b83506.webp",
   "media-generation-garden-keeper-battle-back-full-0-18f7ce10-09f8-4833-b06e-097bcfaaf4ad.webp",
   "media-generation-tech-tinkerer-battle-back-full-0-3246f651-a0a6-4add-9a5e-1c8e146068e6.webp"],
  ["Mom White apron straps cross at the back (plausible construction, not in the front view).",
   "Dojo Student: CYAN capsule lock honoured, NO red wristbands.",
   "Garden Keeper: long grey-streaked braid lock honoured.",
   "Tech Tinkerer: capsule reads as a faceted crystal shape, not the standard round capsule."]),
 (6, "Shopkeeper (back), Krix, Syndicate, Liberation (worlds)", "warm medium tan 2 (Shopkeeper, Syndicate Grunt), dark brown 1 (Krix), light 1 (Liberation Front)",
  ["media-generation-shopkeeper-battle-back-fullsiz-0-a49eac9d-6b56-410c-98f1-28c8edec5b51.webp",
   "media-generation-krix-world-views-core100-0-3a03baab-6449-4bd0-b9d1-60d41cfda8d3.webp",
   "media-generation-syndicate-grunt-world-views-co-0-80efd17c-aeb9-416d-81d2-454955426ab0.webp",
   "media-generation-liberation-front-world-views-c-0-bf26377e-db5a-4fd9-979c-a15f9029580b.webp"],
  ["Shopkeeper: generator mirrored the large yellow sun print onto the BACK of the apron too.",
   "Krix world sheet follows held canon (dreadlocks + gold tooth), resolving the earlier drift flag in favour of canon over the v1 front's short curls.",
   "Syndicate world sheet is chibi-proportioned, matching its chibi reference front.",
   "Syndicate world order actually rendered front, left, back, right — atlas maps actual order.",
   "Liberation megaphone raised (lock honoured); armband PLAIN yellow, no baked text (unlike the reference front)."]),
 (7, "Lark — model, world, walk, battle front", "deep brown 1 (Lark, per brief)",
  ["media-generation-lark-model-sheet-core100-0-12510a68-0407-4df6-9a28-1f787527dd8c.webp",
   "media-generation-lark-world-views-core100-0-13dac2fa-485b-40ef-a6d5-8ba246c63612.webp",
   "media-generation-lark-walk-frames-core100-0-c8072c40-907b-448c-a26b-afa9a05db20d.webp",
   "media-generation-lark-battle-front-fullsize-cor-0-d71281a9-07ce-48a3-beab-fb776d6147d7.webp"],
  ["Lark is the LOCKED 35th character — NO prior name/identity, NOT a rename, NOT Merv, NOT any existing character. Harbor City ferry-dock dispatcher, tide-board keeper. Lark works the dock; Merv works the boat.",
   "Chest tide-mark renders as a wave EMBLEM, not lettered MAINFRAME (prompts said 'wave tide-mark' + 'no text' to avoid garbled lettering).",
   "Model-sheet coat has a HOOD (generator-added, not in the brief); world/battle sheets show a collar instead.",
   "Walk sheet top band rendered 6 figures (duplicate front + extra left), not 4 — atlas uses the bottom band only (4 steps) + world cells for idle.",
   "No baked shadow in any sheet. No name in any prompt (no reference image exists for Lark)."]),
 (8, "Lark — battle back, portrait", "deep brown 1 (Lark, per brief)",
  ["media-generation-lark-battle-back-fullsize-core-0-404b8662-1ecb-4834-90e3-b4d17146488c.webp",
   "media-generation-lark-portrait-core100-0-b6cd1e34-52e2-4543-92c1-4f773291d030.webp"],
  ["Battle back is a true back (no face visible); whistle lanyard loops to the belt at the back; slate under the arm shows chalk grid marks.",
   "Portrait: wave clip, brass whistle on navy lanyard, cream shirt wave trim; sleeves cropped by the portrait frame.",
   "No baked shadow. No name in any prompt."]),
]

for num, title, tones, imgs, flags in BATCHES:
    figs = "\n".join(
        '  <figure><img src="%s"><figcaption>%s</figcaption></figure>' % (f, f) for f in imgs)
    fl = "\n".join("  <li>%s</li>" % x for x in flags)
    html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Core100 show sheet — batch %d: %s</title>
<style>body{font-family:sans-serif;max-width:1100px;margin:2em auto;padding:0 1em}img{max-width:100%%;background:#ddd}figure{margin:1em 0}figcaption{font-size:12px;word-break:break-all;color:#444}</style></head>
<body><h1>Core100 show sheet — batch %d: %s</h1>
<p><b>Skin-tone count (this batch):</b> %s</p>
<p><b>Worker eye-check:</b> PASS as draft for all sheets below. Worker eye-check is draft only — Mars eye-check still owed.</p>
<h2>Eye-check flags</h2><ul>
%s
</ul><h2>Sheets</h2>
%s
<p><i>Staged only — not PR'd, not wired, not live. No character name was used in any generation prompt; reference image first + visible attributes only.</i></p>
</body></html>""" % (num, title, num, title, tones, fl, figs)
    out = "core100-show-batch-%d-2026-10-26.html" % num
    with open(os.path.join(D, out), "w") as f:
        f.write(html)
    print("OK", out)
