import { loadManifest, playClip, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
const acts = ["guard","attack-punch","attack-front-kick","attack-roundhouse-kick","attack-karate-kick","attack-knee","attack-block","attack-mixed","dance"];
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved);
  for (const act of acts) {
    const r = playClip(manifest, slot, act);
    console.log(slot + " " + act + "_first=" + JSON.stringify(r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames, preview: r.clip.preview, verification: r.clip.verification } : null));
  }
}
const family = manifest.clips.filter(c => c.id.startsWith("cmu-"));
console.log("family_cmu_fighting_count=" + family.length);
for (const c of family) console.log("family id=" + c.id + " action=" + c.action + " frames=" + c.frames + " preview=" + c.preview + " verification=" + c.verification);
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
console.log("retarget_pending=" + manifest.clips.filter(c => c.retarget_status === "pending").length + "/" + manifest.clips.length);
