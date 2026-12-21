// Worker run0280 loader check for batch 2852 GUARD - written firsthand in this session
import { loadManifest, playClip, listActions, pendingReason } from "/home/hatch/workspace/mochiichao-work/western-heart-anims/wiring-loader.ts";
import * as fs from "node:fs";

const LANE = "/home/hatch/workspace/mochiichao-work/western-heart-anims";
const m = loadManifest(`${LANE}/wiring-manifest.json`);
const retarget = JSON.parse(fs.readFileSync(`${LANE}/retarget-manifest.json`, "utf-8"));

console.log(JSON.stringify({ clips_total: m.clips.length }));
console.log(JSON.stringify({ pending_not_wired_count: m.pending_not_wired.length, pending_actions: m.pending_not_wired.map((p: any) => p.action) }));
console.log(JSON.stringify({ retarget_top_keys: Object.keys(retarget), retarget_format: retarget.format ?? null, retarget_batch: retarget.batch ?? null }));
if (Array.isArray(retarget.entries)) console.log(JSON.stringify({ retarget_entries: retarget.entries.length }));
if (Array.isArray(retarget.clips)) console.log(JSON.stringify({ retarget_clips: retarget.clips.length }));

const rs: Record<string, number> = {};
for (const c of m.clips) rs[c.retarget_status] = (rs[c.retarget_status] ?? 0) + 1;
console.log(JSON.stringify({ wiring_retarget_status_counts: rs }));

const vs: Record<string, number> = {};
for (const c of m.clips) vs[c.verification] = (vs[c.verification] ?? 0) + 1;
console.log(JSON.stringify({ verification_counts: vs }));

for (const slot of ["human-player", "human-npc"]) {
  const acts = listActions(m, slot);
  let resolved = 0;
  for (const a of acts) if (playClip(m, slot, a)) resolved++;
  console.log(JSON.stringify({ slot, actions_count: acts.length, resolved_count: resolved }));
}

for (const slot of ["human-player", "human-npc"]) {
  const r = playClip(m, slot, "guard");
  console.log(JSON.stringify({ slot, guard_first_resolved: r ? { id: r.clip.id, clip_name: r.clip.clip_name, frames: r.clip.frames ?? null, verification: r.clip.verification, preview: r.clip.preview, path: r.path } : null }));
}

m.clips.forEach((c: any, i: number) => {
  if (c.action === "guard") console.log(JSON.stringify({ strict_guard_index: i, id: c.id, clip_name: c.clip_name, frames: c.frames ?? null, verification: c.verification, preview: c.preview, characters: c.characters, source_path: c.source_path, staged_path: c.staged_path }));
});

for (const a of ["intro", "attack-kick", "A_TPose", "attack-kick (from 143_24)"]) {
  const pr = pendingReason(m, a);
  console.log(JSON.stringify({ action: a, playClip_player: playClip(m, "human-player", a) ? "resolved" : null, playClip_npc: playClip(m, "human-npc", a) ? "resolved" : null, pendingReason_present: pr !== null, pendingReason_len: pr ? pr.length : 0 }));
}
