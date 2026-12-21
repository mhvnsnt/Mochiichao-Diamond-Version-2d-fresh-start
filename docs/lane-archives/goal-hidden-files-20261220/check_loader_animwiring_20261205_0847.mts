import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
}
const probeActions = ["idle","walk","run","guard","attack-punch","attack-front-kick","hit","faint","talk","wave","dance","sit","drink","reaction-anger"];
for (const a of probeActions) {
  const r = playClip(manifest, "human-player", a);
  console.log("probe " + a + "=" + JSON.stringify(r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames, preview: r.clip.preview, verification: r.clip.verification, path: r.path } : null));
}
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
for (const p of manifest.pending_not_wired) console.log("pending action=" + p.action + " reason_len=" + p.reason.length + " pendingReason_len=" + (pendingReason(manifest, p.action)?.length ?? -1));
const pendingRetarget = manifest.clips.filter(c => c.retarget_status === "pending").length;
console.log("retarget_pending=" + pendingRetarget + "/" + manifest.clips.length);
// verification split
const counts: Record<string, number> = {};
for (const c of manifest.clips) counts[c.verification] = (counts[c.verification]||0)+1;
console.log("verification_split=" + JSON.stringify(counts));
