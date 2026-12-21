// Worker loader check for batch 2907 DANCE - run0547, written firsthand in this session
import * as fs from "node:fs";
import * as path from "node:path";
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";

const LANE = "/home/hatch/workspace/mochiichao-work/western-heart-anims";
const manifest = loadManifest(path.join(LANE, "wiring-manifest.json"));
const retarget = JSON.parse(fs.readFileSync(path.join(LANE, "retarget-manifest.json"), "utf-8"));

console.log(`clips_total=${manifest.clips.length}`);
console.log(`pending_not_wired=${manifest.pending_not_wired.length} list=${JSON.stringify(manifest.pending_not_wired.map((p: any) => p.action))}`);
console.log(`retarget_manifest_clips=${Array.isArray(retarget.clips) ? retarget.clips.length : "n/a"}`);
const retargetCounts: Record<string, number> = {};
for (const c of manifest.clips) retargetCounts[c.retarget_status] = (retargetCounts[c.retarget_status] ?? 0) + 1;
console.log(`wiring_retarget_status=${JSON.stringify(retargetCounts)}`);
const verCounts: Record<string, number> = {};
for (const c of manifest.clips) verCounts[c.verification] = (verCounts[c.verification] ?? 0) + 1;
console.log(`verification_counts=${JSON.stringify(verCounts)}`);

for (const slot of ["human-player", "human-npc"]) {
  const actions = listActions(manifest, slot);
  let resolved = 0;
  for (const a of actions) if (playClip(manifest, slot, a)) resolved++;
  console.log(`${slot} actions=${actions.length} resolved=${resolved}`);
  const dance = playClip(manifest, slot, "dance");
  console.log(`${slot} DANCE_first_resolved=${dance ? `${dance.clip.id} | ${dance.clip.clip_name} | frames ${dance.clip.frames} | ${dance.path} | preview ${dance.clip.preview} | ${dance.clip.verification}` : "null"}`);
  const run = playClip(manifest, slot, "run");
  console.log(`${slot} RUN_first_resolved=${run ? `${run.clip.id} | ${run.clip.clip_name} | frames ${run.clip.frames} | ${run.path} | preview ${run.clip.preview} | ${run.clip.verification}` : "null"}`);
}

const strictDance = manifest.clips.map((c, i) => ({ c, i })).filter(({ c }) => c.action === "dance");
console.log(`strict_dance_count=${strictDance.length}`);
for (const { c, i } of strictDance) {
  console.log(`strict_dance index=${i} id=${c.id} clip_name=${c.clip_name} frames=${c.frames} preview=${c.preview} verification=${c.verification} characters=${JSON.stringify(c.characters)} staged=${c.staged_path} retarget=${c.retarget_status}`);
}

const family = manifest.clips.map((c, i) => ({ c, i })).filter(({ c }) => `${c.action} ${c.id} ${c.clip_name}`.toLowerCase().includes("dance"));
console.log(`dance_family_count=${family.length}`);
for (const { c, i } of family) {
  console.log(`dance_family index=${i} id=${c.id} action=${c.action} clip_name=${c.clip_name} frames=${c.frames} preview=${c.preview} verification=${c.verification} characters=${JSON.stringify(c.characters)}`);
}

for (const probe of ["intro", "attack-kick", "A_TPose", "attack-kick (from 143_24)"]) {
  const reason = pendingReason(manifest, probe);
  const p1 = playClip(manifest, "human-player", probe);
  const p2 = playClip(manifest, "human-npc", probe);
  console.log(`pending_check action=${JSON.stringify(probe)} reason=${reason ? `present len=${reason.length}` : "absent"} playClip_player=${p1 ? p1.clip.id : "null"} playClip_npc=${p2 ? p2.clip.id : "null"}`);
}

let missingPreviews = 0, missingStaged = 0;
for (const c of manifest.clips) {
  if (!c.preview || !fs.existsSync(path.join(LANE, c.preview))) missingPreviews++;
  if (!c.staged_path || !fs.existsSync(path.join(LANE, c.staged_path))) missingStaged++;
}
console.log(`missing_previews=${missingPreviews} missing_staged=${missingStaged}`);
