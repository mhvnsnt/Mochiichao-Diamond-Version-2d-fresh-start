import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
  for (const act of ["attack-front-kick","attack-karate-kick","attack-roundhouse-kick","attack-spin-kick","attack-jump-kick","attack-knee"]) {
    const r = playClip(manifest, slot, act);
    console.log(slot + " " + act + "_first=" + JSON.stringify(r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames, preview: r.clip.preview, verification: r.clip.verification, path: r.path } : null));
  }
}
const strict = manifest.clips.filter(c => c.action === "attack-front-kick");
console.log("strict_front_kick_count=" + strict.length);
for (const c of strict) console.log("strict id=" + c.id + " frames=" + c.frames + " preview=" + c.preview + " verification=" + c.verification);
const family = manifest.clips.filter(c => c.action.includes("kick") || c.action === "attack-knee");
console.log("family_kick_count=" + family.length);
for (const c of family) console.log("family id=" + c.id + " action=" + c.action + " frames=" + c.frames + " preview=" + c.preview + " verification=" + c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
for (const p of manifest.pending_not_wired) console.log("pending action=" + p.action + " reason_len=" + p.reason.length + " pendingReason_len=" + (pendingReason(manifest, p.action)?.length ?? -1));
console.log("retarget_pending=" + manifest.clips.filter(c => c.retarget_status === "pending").length + "/" + manifest.clips.length);
