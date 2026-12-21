import { loadManifest, playClip, listActions } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log("total_clips=" + manifest.clips.length);
for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0; const missing: string[] = [];
  for (const a of actions) { if (playClip(manifest, slot, a)) resolved++; else missing.push(a); }
  console.log(slot + " actions=" + actions.length + " resolved=" + resolved + " missing=" + JSON.stringify(missing));
}
console.log("pending_not_wired_count=" + manifest.pending_not_wired.length);
console.log("retarget_pending=" + manifest.clips.filter(c => c.retarget_status === "pending").length + "/" + manifest.clips.length);
