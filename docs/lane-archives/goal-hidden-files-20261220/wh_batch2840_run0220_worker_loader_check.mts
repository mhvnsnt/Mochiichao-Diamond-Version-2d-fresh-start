// Batch 2840 WALK loader check (run0220 worker) — absolute paths, full sweep + WALK filter.
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log(`clips: ${manifest.clips.length}`);
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(manifest, slot);
  let ok = 0;
  for (const a of acts) if (playClip(manifest, slot, a)) ok++;
  console.log(`${slot}: actions ${acts.length} resolve ${ok}/${acts.length}`);
}
const runActions = ["walk"];
for (const slot of ["human-player", "human-npc"]) {
  for (const a of runActions) {
    const r = playClip(manifest, slot, a);
    if (r) console.log(`${slot} ${a} => ${r.clip.id} | ${r.clip.clip_name} | frames ${r.clip.frames} | ${r.clip.verification} | ${r.clip.preview}`);
    else console.log(`${slot} ${a} => null`);
  }
}
for (const c of manifest.clips) {
  if (runActions.includes(c.action)) console.log(`clip ${c.action} => ${c.id} | ${c.clip_name} | frames ${c.frames} | ${c.verification} | ${c.preview} | chars ${JSON.stringify(c.characters)}`);
}
for (const a of ["intro", "attack-kick (from 143_24)", "A_TPose"]) {
  const r = playClip(manifest, "human-player", a);
  console.log(`pending ${a} => ${r ? r.clip.id : "null"} | reason: ${pendingReason(manifest, a) ? "present" : "MISSING"}`);
}
const rt = new Map<string, number>();
for (const c of manifest.clips) rt.set(c.retarget_status, (rt.get(c.retarget_status) ?? 0) + 1);
console.log(`retarget: ${[...rt.entries()].map(([k, v]) => `${k}=${v}`).join(" ")}`);
import * as fs from "fs";
const raw = JSON.parse(fs.readFileSync("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json","utf8"));
if (Array.isArray(raw.pending_not_wired)) console.log(`pending_not_wired count: ${raw.pending_not_wired.length}`);
