// Batch ANIMW-0012 GUARD loader check — absolute paths, full sweep + GUARD family (guard + guard-sword).
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log(`clips: ${manifest.clips.length}`);
for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(manifest, slot);
  let ok = 0;
  for (const a of acts) if (playClip(manifest, slot, a)) ok++;
  console.log(`${slot}: actions ${acts.length} resolve ${ok}/${acts.length}`);
}
// GUARD family: manifest actions guard (2 clips) + guard-sword (1 clip), derived from manifest this run
const guardActions = ["guard", "guard-sword"];
for (const slot of ["human-player", "human-npc"]) {
  for (const a of guardActions) {
    const r = playClip(manifest, slot, a);
    if (r) console.log(`${slot} ${a} => ${r.clip.id} | ${r.clip.clip_name} | frames ${r.clip.frames} | ${r.clip.verification} | ${r.clip.preview}`);
    else console.log(`${slot} ${a} => null`);
  }
}
// exhaustive GUARD-family clip lines
for (const c of manifest.clips) {
  if (guardActions.includes(c.action)) console.log(`clip ${c.action} => ${c.id} | ${c.clip_name} | frames ${c.frames} | ${c.verification} | ${c.preview}`);
}
// pending resolutions
for (const a of ["intro", "attack-kick (from 143_24)", "A_TPose"]) {
  const r = playClip(manifest, "human-player", a);
  console.log(`pending ${a} => ${r ? r.clip.id : "null"} | reason: ${pendingReason(manifest, a) ? "present" : "MISSING"}`);
}
// retarget counts
const rt = new Map<string, number>();
for (const c of manifest.clips) rt.set(c.retarget_status, (rt.get(c.retarget_status) ?? 0) + 1);
console.log(`retarget: ${[...rt.entries()].map(([k, v]) => `${k}=${v}`).join(" ")}`);
