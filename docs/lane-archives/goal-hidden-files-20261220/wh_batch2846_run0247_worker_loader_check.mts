// Batch 2846 RUN loader check, run0247, 2026-12-05 autonomous-continue.
// Worker-own fresh check: full sweep + RUN filter via lane wiring-loader.ts.
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";

const manifest = loadManifest("/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json");
console.log(`clips total: ${manifest.clips.length}`);

for (const character of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, character);
  let resolved = 0;
  for (const action of actions) {
    if (playClip(manifest, character, action)) resolved++;
  }
  console.log(`${character} resolve: ${resolved}/${actions.length}`);
  const run = playClip(manifest, character, "run");
  console.log(`${character} RUN first-resolved: ${run ? `${run.clip.id} | ${run.clip.clip_name} | frames ${run.clip.frames} | ${run.clip.verification} | ${run.clip.preview}` : "null"}`);
}

const strict = manifest.clips.map((c, i) => ({ c, i })).filter(({ c }) => c.action === "run");
console.log(`strict action==run clips: ${strict.length}`);
for (const { c, i } of strict) {
  console.log(`index ${i}: ${c.id} | ${c.clip_name} | frames ${c.frames} | ${c.verification} | ${c.preview} | chars ${JSON.stringify(c.characters)}`);
}

for (const action of ["intro", "attack-kick (from 143_24)", "A_TPose"]) {
  const r = playClip(manifest, "human-player", action);
  const reason = pendingReason(manifest, action);
  console.log(`pending ${action}: playClip=${r === null ? "null" : "non-null"} reason=${reason ? "present" : "MISSING"}`);
}

const retargetPending = manifest.clips.filter((c) => c.retarget_status === "pending").length;
console.log(`retarget pending: ${retargetPending}/${manifest.clips.length}`);
console.log(`pending_not_wired count: ${manifest.pending_not_wired.length}`);
