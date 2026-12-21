import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
}
for (const slot of ["human-player", "human-npc"]) {
  const r = playClip(manifest, slot, "attack-punch");
  console.log(slot + " punch_first=" + JSON.stringify(r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames, preview: r.clip.preview, verification: r.clip.verification, path: r.path } : null));
  const w = playClip(manifest, slot, "attack-punch");
  console.log(slot + " punch_first2=" + JSON.stringify(w ? { id: w.clip.id, clip_name: w.clip.clip_name, frames: w.clip.frames, preview: w.clip.preview, verification: w.clip.verification, path: w.path } : null));
}
const strict = manifest.clips.map((c, i) => ({ i, c })).filter(x => x.c.action === "attack-punch");
console.log("strict_punch_count=" + strict.length);
for (const x of strict) console.log("strict_guard index=" + x.i + " id=" + x.c.id + " clip_name=" + x.c.clip_name + " frames=" + x.c.frames + " preview=" + x.c.preview + " verification=" + x.c.verification);
const family = manifest.clips.map((c, i) => ({ i, c })).filter(x => (x.c.action + " " + x.c.id + " " + x.c.clip_name).toLowerCase().includes("attack-punch"));
console.log("family_punch_count=" + family.length);
for (const x of family) console.log("family_guard index=" + x.i + " id=" + x.c.id + " action=" + x.c.action + " clip_name=" + x.c.clip_name + " frames=" + x.c.frames + " preview=" + x.c.preview + " verification=" + x.c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
for (const p of manifest.pending_not_wired) console.log("pending action=" + p.action + " reason_len=" + p.reason.length + " pendingReason_len=" + (pendingReason(manifest, p.action)?.length ?? -1));
const pendingRetarget = manifest.clips.filter(c => c.retarget_status === "pending").length;
console.log("retarget_pending=" + pendingRetarget + "/" + manifest.clips.length);
